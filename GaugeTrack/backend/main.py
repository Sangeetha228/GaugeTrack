import os, uuid, json, calendar
from datetime import date, timedelta, datetime, timezone
from pathlib import Path
from fastapi import FastAPI, HTTPException, Depends, UploadFile, File, Form
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session
from pydantic import BaseModel
import jwt
from pwdlib import PasswordHash
from dotenv import load_dotenv
load_dotenv()
engine=create_engine(os.getenv('DATABASE_URL','sqlite:///./gauges.db'),pool_pre_ping=True)
SECRET=os.getenv('JWT_SECRET','local-demo-change-this-secret')
app=FastAPI(title='GaugeTrack Pro'); app.add_middleware(CORSMiddleware,allow_origins=['http://localhost:5173','http://127.0.0.1:5173'],allow_methods=['*'],allow_headers=['*'])
passwords=PasswordHash.recommended(); oauth=OAuth2PasswordBearer(tokenUrl='login'); uploads=Path('uploads'); uploads.mkdir(exist_ok=True)
with engine.begin() as c:
 for table,cols in [('users','username VARCHAR(80) PRIMARY KEY, password VARCHAR(255), role VARCHAR(30)'),('gauges','id VARCHAR(40) PRIMARY KEY, department VARCHAR(100), section VARCHAR(100), name VARCHAR(150), kind VARCHAR(100), serial VARCHAR(100), spec VARCHAR(200), manufacturer VARCHAR(100), registered VARCHAR(10), gauge_code VARCHAR(40) UNIQUE, frequency INTEGER, calibrated VARCHAR(10), due VARCHAR(10), status VARCHAR(50)'),('events','id VARCHAR(40) PRIMARY KEY, gauge_id VARCHAR(40), actor VARCHAR(80), action VARCHAR(80), note TEXT, created VARCHAR(40)'),('documents','id VARCHAR(40) PRIMARY KEY, gauge_id VARCHAR(40), category VARCHAR(80), filename VARCHAR(255), stored VARCHAR(255)'),('requests','id VARCHAR(40) PRIMARY KEY, gauge_id VARCHAR(40), kind VARCHAR(80), details TEXT, new_due VARCHAR(10), status VARCHAR(40)')]:
  c.execute(text(f'CREATE TABLE IF NOT EXISTS {table} ({cols})'))
 for role in ['admin','user','qc','lab']:
  if not c.execute(text('SELECT username FROM users WHERE username=:u'),{'u':role}).first(): c.execute(text('INSERT INTO users VALUES (:u,:p,:r)'),{'u':role,'p':passwords.hash(os.getenv('DEMO_PASSWORD','Demo123!')),'r':role})
def db():
 with Session(engine) as s: yield s
def rows(s,q,p=None): return [dict(r) for r in s.execute(text(q),p or {}).mappings()]
def user(token=Depends(oauth)):
 try: return jwt.decode(token,SECRET,algorithms=['HS256'])
 except jwt.InvalidTokenError: raise HTTPException(401,'Invalid or expired login')
def allow(u,*roles):
 if u['role'] not in (*roles,'admin'): raise HTTPException(403,'Role not permitted')
def log(s,g,u,a,n=''):
 s.execute(text('INSERT INTO events VALUES (:id,:g,:u,:a,:n,:t)'),dict(id=str(uuid.uuid4()),g=g,u=u['sub'],a=a,n=n,t=datetime.now(timezone.utc).isoformat()))
def gauge(s,g):
 r=rows(s,'SELECT * FROM gauges WHERE id=:g',{'g':g})
 if not r: raise HTTPException(404,'Gauge not found')
 return r[0]
def addmonths(d,m):
 y=d.year+(d.month-1+m)//12; mo=(d.month-1+m)%12+1; return date(y,mo,min(d.day,calendar.monthrange(y,mo)[1]))
@app.post('/login')
def login(f:OAuth2PasswordRequestForm=Depends(),s:Session=Depends(db)):
 r=rows(s,'SELECT * FROM users WHERE username=:u',{'u':f.username})
 if not r or not passwords.verify(f.password,r[0]['password']): raise HTTPException(401,'Invalid credentials')
 role=r[0]['role']; return {'access_token':jwt.encode({'sub':f.username,'role':role,'exp':datetime.now(timezone.utc)+timedelta(hours=8)},SECRET,algorithm='HS256'),'role':role}
class Registration(BaseModel):
 department:str; section:str; name:str; kind:str; serial:str; spec:str; manufacturer:str
@app.get('/gauges')
def list_gauges(u=Depends(user),s:Session=Depends(db)): return rows(s,'SELECT * FROM gauges ORDER BY registered DESC')
@app.post('/gauges')
def register(r:Registration,u=Depends(user),s:Session=Depends(db)):
 allow(u,'user'); g=str(uuid.uuid4()); p=r.model_dump(); p.update(id=g,registered=str(date.today()),status='Pending QC'); s.execute(text('INSERT INTO gauges (id,department,section,name,kind,serial,spec,manufacturer,registered,status) VALUES (:id,:department,:section,:name,:kind,:serial,:spec,:manufacturer,:registered,:status)'),p); log(s,g,u,'Registered'); s.commit(); return {'id':g}
# action: allowed role, expected state, next state
FLOW={'approve':('qc','Pending QC','Registered'),'reject':('qc','Pending QC','Rejected'),'share':('qc','Registered','Awaiting handover'),'handover_ok':('user','Awaiting handover','Ready for lab'),'handover_fail':('user','Awaiting handover','Abnormality pending'),'dispatch':('qc','Ready for lab','At lab'),'calibration_pass':('lab','At lab','Draft review'),'calibration_fail':('lab','At lab','Abnormality pending'),'return':('qc','Draft review','Returned'),'update_dates':('qc','Returned','Dates updated'),'print_sticker':('qc','Dates updated','Sticker printed'),'paste_sticker':('qc','Sticker printed','Returned to user'),'scan':('user','Returned to user','Certificate scanned'),'archive':('qc','Certificate scanned','Registered'),'approve_abnormality':('qc','Abnormality pending','NC area')}
class Action(BaseModel):
 action:str; note:str=''; frequency:int=6; calibration_date:date|None=None; gauge_code:str=''
@app.post('/gauges/{g}/action')
def action(g:str,a:Action,u=Depends(user),s:Session=Depends(db)):
 r=gauge(s,g)
 if a.action not in FLOW: raise HTTPException(400,'Unknown action')
 role,old,new=FLOW[a.action]; allow(u,role)
 if r['status']!=old: raise HTTPException(409,'Invalid workflow transition')
 p={'g':g,'old':old,'new':new}; extra=''
 if a.action=='approve':
  if a.frequency not in (6,12): raise HTTPException(400,'Frequency must be 6 or 12 months')
  p.update(code=a.gauge_code.strip() or 'GA-'+uuid.uuid4().hex[:8].upper(),freq=a.frequency,due=str(addmonths(date.today(),a.frequency))); extra=', gauge_code=:code, frequency=:freq, due=:due'
 if a.action=='update_dates':
  d=a.calibration_date or date.today()
  if d>date.today(): raise HTTPException(400,'Calibration date cannot be in the future')
  p.update(cal=str(d),due=str(addmonths(d,r['frequency']))); extra=', calibrated=:cal, due=:due'
 if a.action in ('reject','handover_fail','calibration_fail') and not a.note.strip(): raise HTTPException(400,'Reason required')
 if a.action in ('calibration_pass','scan','archive'):
  category='Draft certificate' if a.action=='calibration_pass' else 'Final certificate'
  if not rows(s,'SELECT id FROM documents WHERE gauge_id=:g AND category=:c',{'g':g,'c':category}): raise HTTPException(400,f'Upload {category} first')
 result=s.execute(text('UPDATE gauges SET status=:new'+extra+' WHERE id=:g AND status=:old'),p)
 if result.rowcount!=1: raise HTTPException(409,'State changed; refresh')
 log(s,g,u,a.action,a.note); s.commit(); return {'status':new}
@app.get('/gauges/{g}/history')
def history(g:str,u=Depends(user),s:Session=Depends(db)): return rows(s,'SELECT * FROM events WHERE gauge_id=:g ORDER BY created',{'g':g})
@app.get('/gauges/{g}/documents')
def documents(g:str,u=Depends(user),s:Session=Depends(db)): return rows(s,'SELECT id,category,filename FROM documents WHERE gauge_id=:g',{'g':g})
@app.post('/gauges/{g}/documents')
async def upload(g:str,category:str=Form(...),file:UploadFile=File(...),u=Depends(user),s:Session=Depends(db)):
 gauge(s,g); ext=Path(file.filename or '').suffix.lower(); data=await file.read(10*1024*1024+1)
 if ext not in ('.pdf','.png','.jpg','.jpeg') or len(data)>10*1024*1024: raise HTTPException(400,'PDF/JPG/PNG only, max 10 MB')
 i=str(uuid.uuid4()); stored=i+ext; (uploads/stored).write_bytes(data); s.execute(text('INSERT INTO documents VALUES (:i,:g,:c,:f,:s)'),dict(i=i,g=g,c=category,f=Path(file.filename).name,s=stored)); log(s,g,u,'Document uploaded',category); s.commit(); return {'id':i}
@app.get('/documents/{i}')
def download(i:str,u=Depends(user),s:Session=Depends(db)):
 r=rows(s,'SELECT * FROM documents WHERE id=:i',{'i':i})
 if not r: raise HTTPException(404,'Not found')
 return FileResponse(uploads/r[0]['stored'],filename=r[0]['filename'])
class Request(BaseModel):
 gauge_id:str; kind:str; details:str; new_due:date|None=None
@app.get('/requests')
def requests(u=Depends(user),s:Session=Depends(db)): return rows(s,'SELECT * FROM requests')
@app.post('/requests')
def request(r:Request,u=Depends(user),s:Session=Depends(db)):
 allow(u,'user'); gauge(s,r.gauge_id)
 if r.kind not in ('Delete','Lost','Not required','Extension') or not r.details.strip(): raise HTTPException(400,'Invalid request')
 if r.kind=='Extension' and (not r.new_due or r.new_due<=date.today()): raise HTTPException(400,'Future due date required')
 s.execute(text('INSERT INTO requests VALUES (:i,:g,:k,:d,:n,:s)'),dict(i=str(uuid.uuid4()),g=r.gauge_id,k=r.kind,d=r.details,n=str(r.new_due) if r.new_due else None,s='Pending user approval')); s.commit(); return {'ok':True}
@app.post('/requests/{i}/{decision}')
def decide(i:str,decision:str,u=Depends(user),s:Session=Depends(db)):
 rr=rows(s,'SELECT * FROM requests WHERE id=:i',{'i':i})
 if not rr: raise HTTPException(404,'Not found')
 r=rr[0]; state=r['status']
 if state not in ('Pending user approval','Pending QC'): raise HTTPException(409,'Already resolved')
 allow(u,'user' if state=='Pending user approval' else 'qc')
 if decision not in ('approve','reject'): raise HTTPException(400,'Invalid decision')
 new='Rejected' if decision=='reject' else ('Pending QC' if state=='Pending user approval' else 'Approved')
 s.execute(text('UPDATE requests SET status=:n WHERE id=:i'),{'n':new,'i':i})
 if new=='Approved':
  if r['kind']=='Extension': s.execute(text('UPDATE gauges SET due=:d WHERE id=:g'),{'d':r['new_due'],'g':r['gauge_id']})
  else: s.execute(text('UPDATE gauges SET status=:n WHERE id=:g'),{'n':{'Delete':'Retired','Lost':'Lost','Not required':'Calibration exempt'}[r['kind']],'g':r['gauge_id']})
 log(s,r['gauge_id'],u,'Request '+new,r['kind']); s.commit(); return {'status':new}

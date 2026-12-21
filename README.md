
# GaugeTrack Pro
### Industrial Gauge & Calibration Management System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)

## Project Overview

GaugeTrack Pro is a full-stack industrial Gauge and Calibration
Management System designed to digitize and streamline quality
control operations in manufacturing environments.

The application manages the complete gauge lifecycle, from initial
registration and QC verification to calibration scheduling,
laboratory verification, certificate management, abnormality
handling and final approval.

The system is designed to reduce manual documentation, improve
instrument traceability, minimize missed calibration deadlines
and support efficient quality management operations.

## Project Objectives

- Digitize manual gauge management processes.
- Centralize gauge and instrument information.
- Automate calibration due date calculations.
- Track upcoming and overdue calibrations.
- Improve coordination between departments.
- Maintain calibration certificates and audit history.
- Manage non-conforming instruments.
- Support role-based verification and approvals.

## Key Features

### 1. Interactive Dashboard

- Total gauge overview.
- Calibration status monitoring.
- Upcoming calibration tracking.
- Overdue gauge identification.
- Gauge lifecycle visibility.

### 2. Gauge Registration

- Department and section details.
- Instrument name and type.
- Serial number and specification.
- Manufacturer information.
- Registration document uploads.
- Unique gauge identification number.

### 3. Quality Control Management

- Gauge registration verification.
- Approval and rejection workflow.
- Calibration frequency configuration.
- Six-month and one-year calibration cycles.
- Gauge list sharing with user departments.

### 4. Calibration Management

- Gauge handover and physical verification.
- Calibration laboratory dispatch.
- Calibration pass and fail processing.
- Automatic next calibration date calculation.
- Gauge return and verification.
- Calibration history tracking.

### 5. Certificate Management

- Registration document uploads.
- Draft calibration certificate uploads.
- Final certificate management.
- Certificate verification.
- Certificate archiving.

### 6. Abnormality Management

- Failed gauge identification.
- Abnormality reporting.
- QC abnormality approval.
- Non-Conformance (NC) area tracking.
- Abnormality history.

### 7. Calibration Sticker Generation

- Gauge identification number.
- Calibration due date.
- Printable calibration sticker.
- Sticker placement confirmation.

### 8. Request and Approval Management

- Lost gauge requests.
- Gauge deletion requests.
- Calibration extension requests.
- Calibration not required requests.
- User department approval.
- Quality control approval.

### 9. Reports and Audit History

- Gauge master records.
- Search and filtering.
- CSV report export.
- Workflow activity tracking.
- Approval history.
- Gauge lifecycle traceability.

### 10. Authentication

- JWT-based authentication.
- Role-based access control.
- Administrator access.
- User department access.
- Quality control access.
- Calibration laboratory access.

## Technology Stack

| Layer | Technology |
|-------|------------|
| Programming Language | Python |
| Backend Framework | FastAPI |
| Frontend Framework | React.js |
| Frontend Technologies | HTML, CSS, JavaScript |
| Build Tool | Vite |
| ORM | SQLAlchemy |
| Local Database | SQLite |
| Optional Database | MySQL |
| Authentication | JWT |
| API Documentation | Swagger UI |
| Development Environment | VS Code |
| Version Control | Git and GitHub |

## System Architecture

```mermaid
flowchart TD
    A[User Interface - React.js] --> B[REST API - FastAPI]
    B --> C[Authentication and Authorization]
    B --> D[Gauge Management]
    B --> E[Calibration Management]
    B --> F[Approval Management]
    B --> G[Certificate Management]
    C --> H[SQLAlchemy ORM]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I[(SQLite / MySQL)]
```

## Gauge Calibration Workflow

```mermaid
flowchart TD
    A[Gauge Registration] --> B[QC Verification]
    B --> C{Approved?}
    C -->|No| D[Reject Registration]
    C -->|Yes| E[Assign Unique Gauge ID]
    E --> F[Set Calibration Frequency]
    F --> G[Upload Documents]
    G --> H[Calibration Due List]
    H --> I[Gauge Handover]
    I --> J{Physical Verification OK?}
    J -->|No| K[Raise Abnormality]
    J -->|Yes| L[Send to Calibration Lab]
    L --> M[Upload Draft Certificate]
    M --> N{Calibration Passed?}
    N -->|No| K
    K --> O[QC Abnormality Approval]
    O --> P[Move to NC Area]
    N -->|Yes| Q[Return Gauge]
    Q --> R[Update Calibration Dates]
    R --> S[Print Calibration Sticker]
    S --> T[Confirm Sticker Placement]
    T --> U[Upload Final Certificate]
    U --> V[Verify and Archive Certificate]
    V --> W[Calibration Cycle Completed]
```

## User Roles

| Role | Responsibilities |
|------|------------------|
| Administrator | Complete workflow access |
| User Department | Gauge registration, handover and requests |
| Quality Control | Verification, scheduling and approvals |
| Calibration Lab | Calibration results and draft certificates |

## Project Structure

```text
GaugeTrack/
│
├── backend/
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   └── style.css
│   ├── index.html
│   └── package.json
│
└── README.md
```

## Installation and Execution

### Prerequisites

- Python 3.11 or above
- Node.js 20 or above
- Visual Studio Code
- Git
- MySQL Server (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/Nishanthgowda2/GaugeTrack-Pro.git
```

```bash
cd GaugeTrack-Pro
```

Open the GaugeTrack folder if the repository contains it as a
nested directory.

### Step 2: Configure the Python Backend

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
python -m uvicorn main:app --reload
```

Backend URL:

http://localhost:8000

### Step 3: Configure the Frontend

Open a new terminal from the project root.

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

Open the application:

http://localhost:5173

## API Documentation

FastAPI provides interactive REST API documentation.

Swagger UI:

http://localhost:8000/docs

ReDoc:

http://localhost:8000/redoc

## Database Configuration

SQLite is used by default for convenient local execution.

To configure MySQL, create a database:

```sql
CREATE DATABASE gaugetrack CHARACTER SET utf8mb4;
```

Create a `.env` file inside the backend directory.

```env
DATABASE_URL=mysql+pymysql://YOUR_USER:YOUR_PASSWORD@localhost:3306/gaugetrack
JWT_SECRET=replace-with-a-long-random-secret
```

Restart the backend after configuration.

Do not commit the `.env` file or real database credentials
to GitHub.

## Local Demo Credentials

| Role | Username | Password |
|------|----------|----------|
| Administrator | admin | Demo123! |
| User Department | user | Demo123! |
| Quality Control | qc | Demo123! |
| Calibration Lab | lab | Demo123! |

These credentials are intended for local demonstration only.
Replace default credentials before public deployment.

## Business Benefits

- Reduced manual paperwork.
- Improved gauge traceability.
- Centralized calibration records.
- Better coordination between departments.
- Reduced risk of missed calibration deadlines.
- Improved visibility of non-conforming instruments.
- Simplified certificate management.
- Improved audit preparation.

## Testing and Quality Assurance

The project requires validation across the following areas:

- Authentication testing.
- Functional testing.
- API testing.
- Database integration testing.
- Role-based authorization testing.
- Calibration workflow testing.
- Input validation testing.
- User interface testing.
- Browser compatibility testing.
- Security testing.
- Deployment testing.

Python syntax checks have been performed. Full runtime,
browser and MySQL integration testing remain to be completed.

## Future Enhancements

- QR code and barcode scanning.
- Automated email notifications.
- Advanced calibration analytics.
- Excel and PDF report generation.
- Department-level access isolation.
- ERP system integration.
- IoT-based instrument monitoring.
- Cloud deployment and database backups.
- Advanced security and authentication controls.
- Automated unit and integration testing.

## Project Status

This application is an interview prototype demonstrating
industrial gauge and calibration management workflows.

Physical verification, hardcopy certificate verification and
gauge handover are recorded through manual confirmations.

Production deployment, security hardening, comprehensive
testing and infrastructure configuration are pending.

## Developer

**Nishanth B G**

Computer Science Engineering

- GitHub: https://github.com/Nishanthgowda2
- LinkedIn: https://www.linkedin.com/in/nishanthbg/

## Acknowledgement

This project was developed as a technical interview assignment
based on an industrial gauge registration, calibration and
quality control workflow.

---

GaugeTrack Pro — Digital Quality Operations and Calibration Management

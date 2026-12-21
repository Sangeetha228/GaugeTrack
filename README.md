
# GaugeTrack Pro
### Industrial Gauge & Calibration Management System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Netlify](https://img.shields.io/badge/Netlify-00C7B7?style=for-the-badge&logo=netlify&logoColor=white)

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

## Live Demonstration

[![Live Demo](https://img.shields.io/badge/Live_Demo-Launch_Application-00C7B7?style=for-the-badge&logo=netlify&logoColor=white)](https://gauge-management-system.netlify.app/)

**Live Application:**  
https://gauge-management-system.netlify.app/

**GitHub Repository:**  
https://github.com/Sangeetha228/GaugeTrack

## Role-Based Demo Login Credentials

The application provides four dedicated user roles to demonstrate
the complete department-wise gauge management and calibration workflow.

| Role | Email | Password |
|------|-------|----------|
| Admin | sangeethavrushabendra@gmail.com | `Sangeetha's@1234` |
| User Department | sangeethavrushabendra+user@gmail.com | `SangeethaV's@1234` |
| Quality Control (QC) | sangeethavrushabendra+qc@gmail.com | `SangeethaV's@2002` |
| Calibration Laboratory | sangeethavrushabendra+lab@gmail.com | `SangeethaV's@321` |

### How to Access the Application

1. Open the live application link.
2. Enter the email address and password for the respective role.
3. Access the role-specific dashboard.
4. Explore the available features and department-wise workflow.
5. Log out and sign in with another role to demonstrate
   the complete calibration lifecycle.

> These accounts are intended for demonstration and technical
> evaluation purposes only. Please use sample data and avoid
> uploading confidential information.

## Deployment

| Component | Technology |
|-----------|------------|
| Frontend Hosting | Netlify |
| Frontend | React.js |
| Backend | Python FastAPI |
| Database | SQLite / MySQL |
| API Documentation | Swagger UI |
| Version Control | GitHub |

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
| Database Toolkit | SQLAlchemy |
| Local Database | SQLite |
| Optional Database | MySQL |
| Authentication | JWT |
| API Documentation | Swagger UI |
| Development Environment | VS Code |
| Version Control | Git and GitHub |
| Frontend Deployment | Netlify |

## System Architecture

```mermaid
flowchart TD
    A[User Interface - React.js] --> B[REST API - FastAPI]
    B --> C[Authentication and Authorization]
    B --> D[Gauge Management]
    B --> E[Calibration Management]
    B --> F[Approval Management]
    B --> G[Certificate Management]
    C --> H[SQLAlchemy]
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

## User Roles and Responsibilities

| Role | Responsibilities |
|------|------------------|
| Administrator | Complete workflow access and system administration |
| User Department | Gauge registration, physical verification, handover and special requests |
| Quality Control (QC) | Registration verification, gauge ID assignment, calibration scheduling, certificate verification and approvals |
| Calibration Laboratory | Calibration processing, pass/fail results and draft certificate submission |

### Administrator

- Access the overall application.
- Monitor gauge records and calibration activities.
- Review workflow status across departments.
- Access administrative operations and reports.

### User Department

- Register new gauges and measuring instruments.
- Submit instrument details and supporting documents.
- Participate in gauge verification and handover.
- Submit lost, deletion, exemption and extension requests.
- Track gauge status and calibration history.

### Quality Control Department

- Verify gauge registration details.
- Approve or reject gauge registration.
- Assign unique gauge identification numbers.
- Configure calibration frequency.
- Monitor upcoming and overdue calibrations.
- Review abnormalities and special requests.
- Verify calibration certificates.

### Calibration Laboratory

- Receive instruments for calibration.
- Record calibration results.
- Upload draft calibration certificates.
- Report calibration failures.
- Participate in gauge return and verification.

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
git clone https://github.com/Sangeetha228/GaugeTrack.git
```

```bash
cd GaugeTrack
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

**Swagger UI:**

http://localhost:8000/docs

**ReDoc:**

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
| Administrator | admin | `Demo123!` |

These credentials are intended for the original local
development environment only.

For the hosted application, use the email-based credentials
provided in the Role-Based Demo Login Credentials section.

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

Comprehensive runtime, browser, security and database integration
testing are required before production use.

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

The frontend application is publicly accessible through Netlify.

Physical verification, hardcopy certificate verification and
gauge handover are recorded through manual confirmations.

Production security hardening, comprehensive testing and
infrastructure validation remain future requirements.

## Developer

**Sangeetha V**

[![GitHub](https://img.shields.io/badge/GitHub-Sangeetha228-181717?style=for-the-badge&logo=github)](https://github.com/Sangeetha228)

## Acknowledgement

This project was developed as a technical interview assignment
based on an industrial gauge registration, calibration and
quality control workflow.

The application demonstrates the practical implementation of
software development, database management, REST API integration,
role-based authentication and industrial workflow automation.

---

**GaugeTrack Pro — Digital Quality Operations and Calibration Management**

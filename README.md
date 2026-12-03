<<<<<<< HEAD
# Community Healthcare Appointment and Health Camp Management Portal

**Team: THE A-TEAM**

| Member | Registration No. |
|--------|------------------|
| MICHAELA | R26DG013 |
| LAKSHMI | R26DG014 |
| KAVYA | R26DG005 |
| SINCHANA | R26DG024 |

## Overview
A complete, full-stack Community Healthcare Appointment and Health Camp Management Portal built with **Django 6.1**, **Python 3.13**, **MongoDB**, **Django REST Framework**, **HTML5/CSS3/JavaScript**, **Docker** and **Docker Compose**.

## Features
- **Authentication & Authorization** — Secure login/logout, registration, password hashing (bcrypt), role-based access control (Admin, Doctor, Receptionist, Patient, Health Camp Coordinator)
- **Patient Management** — Register, update, view profiles, store medical history, consultation & appointment history
- **Doctor Management** — Registration, profiles, specializations, availability schedules, doctor dashboard
- **Appointment Management** — Book, view doctors, select dates/times, reschedule, cancel, track status (pending/confirmed/completed/cancelled), double-booking prevention
- **Health Camp Management** — Create/edit camps, set dates/locations, register patients, assign doctors, track attendance, participation reports
- **Dashboard & Analytics** — Patient/doctor/appointment/camp counts, charts, recent activities
- **Notifications** — Appointment confirmations, cancellations, reminders, notification history
- **Reporting** — Patient, appointment, doctor, health camp reports with PDF and CSV export
- **Dockerized Deployment** — Django + MongoDB via Docker Compose

## Technology Stack
- **Backend:** Django 6.1.3, Python 3.13, Django REST Framework 3.18.3
- **Database:** MongoDB 9.0 (via PyMongo 4.20.2, repository/service pattern)
- **Frontend:** HTML5, CSS3, JavaScript, Font Awesome, Apple-inspired premium design
- **DevOps:** Docker, Docker Compose
- **Testing:** Django Test Framework (21 tests, all passing)
- **Documents:** python-docx, python-pptx, reportlab (PDF)

## Project Structure
```
community-healthcare-portal/
├── backend/                 # Django application
│   ├── manage.py
│   ├── healthcare_portal/   # Project settings & URLs
│   ├── accounts/            # Authentication & RBAC
│   ├── patients/            # Patient management
│   ├── doctors/             # Doctor management
│   ├── appointments/        # Appointment booking (conflict prevention)
│   ├── camps/               # Health camp management
│   ├── dashboard/           # Analytics dashboard
│   ├── notifications/       # Notifications
│   ├── reports/             # PDF/CSV report export
│   ├── core/                # MongoDB connection & repository pattern
│   ├── scripts/             # Seed data & screenshot capture
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env.example
├── frontend/
│   ├── static/css/style.css     # Premium Apple-inspired design system
│   ├── static/js/
│   └── templates/               # Django HTML templates
├── screenshots/               # Real application screenshots (11)
├── reports/                   # Academic report (docx, pdf)
├── presentation/              # Academic presentation (pptx)
├── docs/                      # Documentation
├── docker-compose.yml
├── .env.example
├── .gitignore
├── AGENTS.md                  # Agent skill configuration
├── SKILLS-INVENTORY.md        # Installed agent skills inventory
├── SKILLS-INSTALLATION-REPORT.md # Skills installation report
└── README.md
```

## Quick Start (Docker Compose)

### Prerequisites
- Docker & Docker Compose installed

### Run the application
```bash
# Clone the repository
git clone <repository-url>
cd community-healthcare-portal

# Configure environment
cp backend/.env.example backend/.env
# Edit backend/.env with your settings (optional for local dev)

# Build and start
docker compose up --build

# Access the application
# http://localhost:8080
```

### Demo login credentials (fictitious demonstration data)
| Role | Email | Password |
|------|-------|----------|
| Admin | admin@healthcare.demo | AdminPass123! |
| Receptionist | reception@healthcare.demo | RecPass123! |
| Doctor | dr.smith@healthcare.demo | DocPass123! |
| Patient | alice.johnson@demo.com | PatientPass123! |
| Health Camp Coordinator | camps@healthcare.demo | CampPass123! |

> **Note:** All passwords end with `Pass123!`. All data is fictitious demonstration data — no real patient information is used.

## Local Development (without Docker)
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Ensure MongoDB is running on 127.0.0.1:27017
python manage.py runserver
# Access http://127.0.0.1:8000
```

## Seed Demonstration Data
```bash
cd backend
python manage.py shell < scripts/seed_data.py
```

## Run Tests
```bash
cd backend
python manage.py test accounts patients doctors appointments camps dashboard reports
```

## GitHub Publication
1. Each student creates their own GitHub account.
2. Initialize a git repository: `git init`
3. Add files: `git add .`
4. Commit: `git commit -m "Initial commit: Community Healthcare Portal"`
5. Create repository on GitHub: `community-healthcare-appointment-management-portal`
6. Add remote: `git remote add origin <your-repo-url>`
7. Push: `git push -u origin main`

**Never commit** `.env` files, passwords, API keys, database credentials, or private patient information.

## Contribution Plan
- **MICHAELA (R26DG013)** — Project lead, authentication & authorization module, Docker deployment
- **LAKSHMI (R26DG014)** — Frontend UI/UX design, premium Apple-inspired interface, responsive layouts
- **KAVYA (R26DG005)** — Backend API development, Django REST Framework, appointment management
- **SINCHANA (R26DG024)** — MongoDB database design, health camp module, reporting & documentation

## Academic Deliverables
- `reports/project-report.docx` — Premium academic project report (Word)
- `reports/project-report.pdf` — PDF version of the report
- `presentation/project-presentation.pptx` — Apple Keynote-inspired presentation
- `screenshots/` — Real application screenshots for documentation

## License
MIT

## Disclaimer
This is an academic project demonstration. All patient data, doctor data, and credentials are fictitious and created solely for demonstration purposes.
=======
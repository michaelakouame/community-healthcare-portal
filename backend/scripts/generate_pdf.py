"""
Generate the premium academic project report (.pdf) using reportlab.
Mirrors the DOCX content: cover page, team, registration numbers, placeholders,
acknowledgement, abstract, TOC, all chapters, tables, screenshots, headers/footers.
"""

import os, sys, django
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch, mm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph,
                                Spacer, Table, TableStyle, Image, PageBreak,
                                NextPageTemplate, HRFlowable)
from PIL import Image as PILImage

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "healthcare_portal.settings")
django.setup()

OUT = "/Users/umbaconsultingengineers/Downloads/community-healthcare-portal/reports/project-report.pdf"
SCREENSHOTS = "/Users/umbaconsultingengineers/Downloads/community-healthcare-portal/screenshots"

PRIMARY = HexColor("#0A6EBD")
DARK = HexColor("#1D1D1F")
GRAY = HexColor("#86868B")
LIGHT = HexColor("#F5F5F7")

PAGE_W, PAGE_H = A4
MARGIN = 0.9 * inch

styles = {}
styles["cover_title"] = ParagraphStyle("cover_title", fontName="Helvetica-Bold", fontSize=22,
                                       textColor=PRIMARY, alignment=TA_CENTER, spaceAfter=10)
styles["cover_sub"] = ParagraphStyle("cover_sub", fontName="Helvetica", fontSize=13,
                                     textColor=GRAY, alignment=TA_CENTER, spaceAfter=6)
styles["h1"] = ParagraphStyle("h1", fontName="Helvetica-Bold", fontSize=15, textColor=PRIMARY,
                              spaceBefore=12, spaceAfter=6)
styles["h2"] = ParagraphStyle("h2", fontName="Helvetica-Bold", fontSize=11.5, textColor=PRIMARY,
                              spaceBefore=8, spaceAfter=4)
styles["body"] = ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, textColor=DARK,
                                alignment=TA_JUSTIFY, spaceAfter=6, leading=13)
styles["bullet"] = ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.5, textColor=DARK,
                                  alignment=TA_JUSTIFY, spaceAfter=3, leading=12,
                                  leftIndent=14, bulletIndent=4)
styles["cell"] = ParagraphStyle("cell", fontName="Helvetica", fontSize=7.5, textColor=DARK, leading=9)
styles["cellb"] = ParagraphStyle("cellb", fontName="Helvetica-Bold", fontSize=7.5, textColor=white, leading=9)
styles["caption"] = ParagraphStyle("caption", fontName="Helvetica-Oblique", fontSize=8,
                                   textColor=GRAY, alignment=TA_CENTER, spaceAfter=8)
styles["title"] = ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=16, textColor=PRIMARY,
                                 alignment=TA_CENTER, spaceAfter=8)


def header_footer(canvas, doc):
    canvas.saveState()
    # Header
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(GRAY)
    canvas.drawCentredString(PAGE_W / 2, PAGE_H - 0.55 * inch,
                             "Community Healthcare Portal   |   THE A-TEAM")
    canvas.setStrokeColor(PRIMARY); canvas.setLineWidth(0.5)
    canvas.line(MARGIN, PAGE_H - 0.65 * inch, PAGE_W - MARGIN, PAGE_H - 0.65 * inch)
    # Footer
    canvas.line(MARGIN, 0.65 * inch, PAGE_W - MARGIN, 0.65 * inch)
    canvas.setFont("Helvetica", 7.5)
    canvas.drawCentredString(PAGE_W / 2, 0.5 * inch,
                             f"Community Healthcare Portal  |  Page {doc.page}")
    canvas.restoreState()


doc = BaseDocTemplate(OUT, pagesize=A4,
                      leftMargin=MARGIN, rightMargin=MARGIN,
                      topMargin=0.9 * inch, bottomMargin=0.9 * inch,
                      title="Community Healthcare Appointment and Health Camp Management Portal",
                      author="THE A-TEAM")
frame = Frame(MARGIN, 0.9 * inch, PAGE_W - 2 * MARGIN, PAGE_H - 1.8 * inch, id="main")
doc.addPageTemplates([PageTemplate(id="all", frames=[frame], onPage=header_footer)])

story = []

def P(text, style="body"):
    if isinstance(style, str):
        style = styles[style]
    story.append(Paragraph(text, style))

def B(text):
    story.append(Paragraph(text, styles["bullet"], bulletText="\u2022"))

def SP(h=0.15*inch):
    story.append(Spacer(1, h))

def TBL(headers, rows, widths):
    data = [[Paragraph(h, styles["cellb"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), styles["cell"]) for c in row])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), PRIMARY),
        ("GRID", (0, 0), (-1, -1), 0.4, HexColor("#B0B0B0")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, LIGHT]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(t)
    story.append(Spacer(1, 6))

def IMG(path, max_width=5.8*inch, max_height=5.5*inch, caption=None):
    if not os.path.exists(path):
        story.append(Paragraph(f"[Screenshot not found: {os.path.basename(path)}]",
                               styles["caption"]))
        return
    iw, ih = PILImage.open(path).size
    aspect = ih / iw
    w = max_width
    h = w * aspect
    if h > max_height:
        h = max_height
        w = h / aspect
    img = Image(path, width=w, height=h)
    img.hAlign = "CENTER"
    story.append(img)
    story.append(Spacer(1, 4))
    if caption:
        story.append(Paragraph(caption, styles["caption"]))

def CHAPTER(num, title):
    story.append(Paragraph(f"CHAPTER {num}", styles["h2"]))
    story.append(HRFlowable(width="100%", thickness=0.8, color=PRIMARY, spaceBefore=2, spaceAfter=2))
    story.append(Paragraph(title, styles["h1"]))
    story.append(Spacer(1, 4))

# ===========================================================================
# COVER PAGE
# ===========================================================================
story.append(Spacer(1, 0.8*inch))
P("[UNIVERSITY / INSTITUTE NAME]", "cover_sub")
P("[Department Name]", "cover_sub")
P("[Course / Program Name]", "cover_sub")
story.append(Spacer(1, 0.3*inch))
story.append(HRFlowable(width="60%", thickness=1, color=PRIMARY, hAlign="CENTER"))
story.append(Spacer(1, 0.4*inch))
P("Community Healthcare Appointment and<br/>Health Camp Management Portal", "cover_title")
story.append(Spacer(1, 0.25*inch))
P("A Premium Full-Stack Web Application for Managing Healthcare "
  "Appointments and Community Health Camps", "cover_sub")
story.append(Spacer(1, 0.35*inch))
story.append(HRFlowable(width="60%", thickness=1, color=PRIMARY, hAlign="CENTER"))
story.append(Spacer(1, 0.35*inch))

TBL(["Team Member", "Registration No."], [
    ("MICHAELA", "R26DG013"),
    ("LAKSHMI", "R26DG014"),
    ("KAVYA", "R26DG005"),
    ("SINCHANA", "R26DG024"),
], [2.2*inch, 2.0*inch])
story.append(Spacer(1, 0.3*inch))
P("Submitted in partial fulfillment of the requirements for the award of<br/>[DEGREE NAME]", "cover_sub")
P("[ACADEMIC YEAR]", "cover_sub")
story.append(PageBreak())

# CERTIFICATE
P("CERTIFICATE", "title")
story.append(Spacer(1, 0.2*inch))
P("This is to certify that the project report titled \u201cCommunity Healthcare Appointment and "
  "Health Camp Management Portal\u201d is a bonafide academic project work carried out by:")
story.append(Spacer(1, 0.1*inch))
TBL(["Name", "Registration No."], [
    ("MICHAELA", "R26DG013"),
    ("LAKSHMI", "R26DG014"),
    ("KAVYA", "R26DG005"),
    ("SINCHANA", "R26DG024"),
], [2.2*inch, 2.0*inch])
story.append(Spacer(1, 0.2*inch))
P("under the guidance of [SUPERVISOR NAME], [DESIGNATION], [DEPARTMENT], [INSTITUTE NAME], in "
  "partial fulfillment of the requirements for the award of [DEGREE].")
story.append(Spacer(1, 0.3*inch))
P("[SUPERVISOR NAME]", "body")
P("[DESIGNATION]", ParagraphStyle("s2", parent=styles["body"], fontSize=8.5, textColor=GRAY))
P("[DEPARTMENT], [INSTITUTE NAME]", ParagraphStyle("s3", parent=styles["body"], fontSize=8.5, textColor=GRAY))
P("Place: [PLACE]                                                     Date: [DATE]",
  ParagraphStyle("s4", parent=styles["body"], fontSize=8.5, textColor=GRAY, alignment=TA_CENTER))
story.append(PageBreak())

# DECLARATION
P("DECLARATION", "title")
story.append(Spacer(1, 0.2*inch))
P("We, the undersigned, hereby declare that the project report titled \u201cCommunity Healthcare "
  "Appointment and Health Camp Management Portal\u201d is our original work and has not been "
  "submitted to any other institution for the award of any degree or diploma. All information "
  "contained herein is true to the best of our knowledge.")
story.append(Spacer(1, 0.3*inch))
TBL(["Name", "Registration No.", "Signature"], [
    ("MICHAELA", "R26DG013", ""),
    ("LAKSHMI", "R26DG014", ""),
    ("KAVYA", "R26DG005", ""),
    ("SINCHANA", "R26DG024", ""),
], [1.8*inch, 1.6*inch, 2.2*inch])
story.append(Spacer(1, 0.3*inch))
P("Place: [PLACE]                                                     Date: [DATE]",
  ParagraphStyle("s5", parent=styles["body"], fontSize=8.5, textColor=GRAY, alignment=TA_CENTER))
story.append(PageBreak())

# ACKNOWLEDGEMENT
P("ACKNOWLEDGEMENT", "title")
story.append(Spacer(1, 0.2*inch))
P("We express our sincere gratitude to our project supervisor [SUPERVISOR NAME] for their "
  "invaluable guidance, continuous encouragement, and constructive feedback throughout the "
  "development of this project. Their expertise and support were instrumental in shaping this work.")
P("We thank [INSTITUTE NAME] and the [DEPARTMENT NAME] for providing the necessary resources, "
  "infrastructure, and academic environment that enabled the successful completion of this project.")
P("We also extend our thanks to our families and friends for their constant support and "
  "encouragement. Finally, we thank all those who contributed directly or indirectly to this project.")
story.append(PageBreak())

# ABSTRACT
P("ABSTRACT", "title")
story.append(Spacer(1, 0.2*inch))
P("The Community Healthcare Appointment and Health Camp Management Portal is a comprehensive "
  "web-based application designed to streamline healthcare service delivery within a community. "
  "The system enables patients to register, book appointments with doctors, and participate in "
  "health camps, while providing doctors, receptionists, and administrators with efficient tools "
  "to manage patient records, schedules, and camp operations.")
P("The application is built using Django 6.1 with Python 3.13 on the backend, MongoDB as the "
  "document database, and Django REST Framework for secure API endpoints. The frontend features "
  "a premium, Apple-inspired SaaS design using HTML5, CSS3, and JavaScript with responsive "
  "layouts for desktop, tablet, and mobile devices. Role-based access control ensures secure "
  "access for five user roles: Admin, Doctor, Receptionist, Patient, and Health Camp Coordinator.")
P("Key features include appointment booking with double-booking prevention, health camp creation "
  "and registration, attendance tracking, a dashboard with real-time statistics, notifications, "
  "and PDF/CSV report exports. The complete application is containerized using Docker and Docker "
  "Compose for reliable local deployment. The system was validated through 21 passing test cases "
  "covering authentication, authorization, patient/doctor registration, appointment booking and "
  "conflict prevention, health camp registration, dashboard statistics, and API validation.")
story.append(PageBreak())

# TABLE OF CONTENTS
P("TABLE OF CONTENTS", "title")
story.append(Spacer(1, 0.2*inch))
P("Right-click / refresh to generate the table of contents in the DOCX version. "
  "This PDF presents chapters sequentially.", "body")
story.append(PageBreak())

# ===========================================================================
# CHAPTERS
# ===========================================================================
CHAPTER(1, "Introduction")
P("Healthcare delivery in community settings often faces challenges such as manual appointment "
  "scheduling, long waiting times, difficulty in tracking patient records, and limited visibility "
  "into health camp participation. The Community Healthcare Appointment and Health Camp Management "
  "Portal addresses these issues by providing a centralized digital platform where patients can "
  "book appointments with doctors and register for health camps online, while healthcare providers "
  "manage schedules, records, and camp operations efficiently.")
P("The application is built using Django 6.1 with Python 3.13 on the backend, MongoDB as the "
  "document database, and Django REST Framework for secure API endpoints. The frontend features a "
  "premium Apple-inspired SaaS design. The system is containerized using Docker and Docker Compose "
  "for reliable local deployment.")

CHAPTER(2, "Background of the Project")
P("Traditional healthcare management in community clinics and camps relies heavily on paper-based "
  "registers, phone-based appointment booking, and manual tracking of attendance. These methods are "
  "error-prone, time-consuming, and lack real-time insights. With the increasing adoption of digital "
  "health solutions, there is a growing need for integrated platforms that unify appointment "
  "scheduling, patient management, and camp coordination under a single system with role-based "
  "security and auditability.")

CHAPTER(3, "Problem Statement")
P("Existing community healthcare processes suffer from the following problems:")
B("Manual appointment booking leads to double-booking and scheduling conflicts.")
B("Patient records are scattered across paper files, making retrieval slow.")
B("Health camp registration and attendance are tracked manually, causing errors.")
B("No centralized dashboard to view statistics such as total patients, doctors, appointments, or active camps.")
B("Lack of role-based access control exposes sensitive patient data to unauthorized users.")

CHAPTER(4, "Project Objectives")
B("Design and develop a role-based healthcare portal for appointments and health camps.", )
B("Implement secure authentication with password hashing and protected routes.")
B("Enable patients to book, reschedule, and cancel appointments without conflicts.")
B("Allow administrators and coordinators to create, manage, and track health camps.")
B("Provide a dashboard with real-time statistics and charts.")
B("Generate PDF and CSV reports for patients, appointments, doctors, and camps.")
B("Containerize the application using Docker and Docker Compose for easy deployment.")

CHAPTER(5, "Project Scope")
P("In scope:")
B("User registration, login, logout, and role-based access control.")
B("Patient, doctor, appointment, and health camp management modules.")
B("Dashboard with analytics and recent activities.")
B("Notifications for appointments and reminders.")
B("PDF and CSV report export.")
B("Dockerized deployment with MongoDB persistence.")
P("Out of scope:")
B("Real-time video consultations.")
B("Integration with external hospital management systems.")
B("Mobile native applications (iOS/Android).")
B("Production-grade multi-tenant SaaS deployment.")

CHAPTER(6, "Existing System")
P("The existing system relies on manual, paper-based processes: patients visit or call the clinic "
  "to book appointments; doctors maintain physical appointment diaries; health camp registrations "
  "are recorded on paper sheets; and attendance is marked manually during camps. There is no "
  "centralized database, no automated reminders, no role-based access control, and no reporting "
  "capability. Data retrieval is slow, and the risk of scheduling conflicts and lost records is high.")

CHAPTER(7, "Proposed System")
P("The proposed system is a web-based Community Healthcare Portal that digitizes and automates "
  "appointment scheduling, patient records, and health camp management. It provides role-based "
  "dashboards for Admin, Doctor, Receptionist, Patient, and Health Camp Coordinator. Appointments "
  "are booked online with automatic double-booking prevention. Health camps can be created with "
  "capacity limits, and patient registrations and attendance are tracked digitally. A dashboard "
  "displays real-time statistics, and reports can be exported as PDF or CSV. The application runs "
  "on Django with MongoDB and is deployed via Docker Compose.")

CHAPTER(8, "Functional Requirements")
TBL(["ID", "Requirement", "Description"], [
    ("FR01", "User Registration", "Users can register with role selection."),
    ("FR02", "Login / Logout", "Secure login with password hashing and session management."),
    ("FR03", "Role-Based Access", "Routes and features restricted by user role."),
    ("FR04", "Patient Registration", "Register new patients with medical history."),
    ("FR05", "Patient Profile", "View and update patient information and history."),
    ("FR06", "Doctor Registration", "Register doctors with specialization and fees."),
    ("FR07", "Doctor Schedule", "Set weekly availability schedules for doctors."),
    ("FR08", "Book Appointment", "Book appointments with date, time, and doctor selection."),
    ("FR09", "Conflict Prevention", "Prevent double-booking of the same doctor slot."),
    ("FR10", "Reschedule / Cancel", "Reschedule or cancel appointments; update status."),
    ("FR11", "Health Camp Creation", "Create camps with date, location, capacity."),
    ("FR12", "Camp Registration", "Patients register for camps; capacity enforced."),
    ("FR13", "Camp Attendance", "Mark attendance for camp participants."),
    ("FR14", "Dashboard", "View real-time statistics and recent activities."),
    ("FR15", "Notifications", "Receive appointment confirmations and reminders."),
    ("FR16", "Reports", "Export reports as PDF/CSV."),
], [0.5*inch, 1.5*inch, 4.6*inch])

CHAPTER(9, "Non-Functional Requirements")
TBL(["ID", "Category", "Description"], [
    ("NFR01", "Security", "bcrypt password hashing, role-based authorization."),
    ("NFR02", "Performance", "Pages load within 3 seconds; indexed MongoDB queries."),
    ("NFR03", "Usability", "Premium Apple-inspired UI with responsive design."),
    ("NFR04", "Reliability", "Docker Compose ensures consistent local deployment."),
    ("NFR05", "Maintainability", "Clean repository/service architecture; documented code."),
    ("NFR06", "Accessibility", "WCAG 2.1 AA contrast and keyboard navigation."),
], [0.5*inch, 1.3*inch, 4.8*inch])

CHAPTER(10, "Feasibility Study")
P("Technical Feasibility: The chosen stack (Django, Python, MongoDB, Docker) is mature, "
  "well-documented, and freely available. PyMongo provides a maintained driver for MongoDB integration.")
P("Economic Feasibility: All components are open-source; no licensing costs are incurred. "
  "Deployment on local infrastructure minimizes expenses.")
P("Operational Feasibility: The interface is intuitive and role-based, requiring minimal training "
  "for healthcare staff.")

CHAPTER(11, "System Architecture")
P("The system follows a three-tier architecture:")
B("Presentation Tier: HTML5/CSS3/JavaScript frontend with Django templates, rendered in the browser.")
B("Application Tier: Django 6.1 with Python 3.13, implementing business logic, authentication, and REST APIs via Django REST Framework.")
B("Data Tier: MongoDB 9.0 document database accessed via PyMongo using a clean repository/service architecture.")
P("Docker Compose orchestrates the Django backend and MongoDB service, with a named volume for "
  "persistent database storage.")

CHAPTER(12, "Use Case Diagram")
P("The use case model identifies actors and their interactions with the system:")
TBL(["Actor", "Use Cases"], [
    ("Patient", "Register, login, book/view/cancel appointment, register for camp, view profile."),
    ("Doctor", "Login, view schedule, manage appointments, mark completion."),
    ("Receptionist", "Register patients/doctors, book appointments, manage camps."),
    ("Health Camp Coordinator", "Create/edit camps, register patients, mark attendance."),
    ("Admin", "Manage users, view all reports, system configuration."),
], [1.5*inch, 5.1*inch])
P("A use case diagram (to be inserted) would show these actors connected to their respective use "
  "cases with the system boundary.", "caption")

CHAPTER(13, "Data Flow Diagrams")
P("Data flows through the system as follows:")
TBL(["Process", "Input", "Output", "Destination"], [
    ("Appointment Booking", "Patient selects doctor, date, time", "Appointment record", "MongoDB (appointments)"),
    ("Health Camp Registration", "Patient selects camp", "Camp registration", "MongoDB (camp_registrations)"),
    ("Dashboard View", "User requests dashboard", "Statistics & activities", "Frontend (browser)"),
    ("Report Export", "User selects report type & format", "PDF/CSV file", "User download"),
], [1.3*inch, 1.6*inch, 1.6*inch, 2.1*inch])
P("A context-level DFD and level-1 DFD (to be inserted) illustrate external entities, processes, "
  "data stores, and data flows.", "caption")

CHAPTER(14, "Database Design")
P("MongoDB collections and their purpose:")
TBL(["Collection", "Description", "Key Fields"], [
    ("users", "Authentication & roles", "email, username, password_hash, role, is_active"),
    ("patients", "Patient records", "patient_id, first_name, last_name, gender, blood_group"),
    ("doctors", "Doctor profiles", "doctor_id, first_name, last_name, specialization, qualification"),
    ("appointments", "Appointment bookings", "appointment_id, patient_id, doctor_id, date, time, status"),
    ("health_camps", "Health camp details", "camp_id, name, location, date, capacity, status"),
    ("camp_registrations", "Camp registrations", "registration_id, camp_id, patient_id, attended"),
    ("notifications", "User notifications", "notification_id, user_id, title, message, is_read"),
    ("doctor_schedules", "Doctor availability", "doctor_id, day_of_week, start_time, end_time"),
], [1.4*inch, 1.7*inch, 3.5*inch])
P("Indexes are defined on frequently queried fields (e.g., patient_id, doctor_id, appointment date, "
  "camp ID) to ensure fast lookups. A partial unique index prevents double-booking of the same doctor slot.")

CHAPTER(15, "UML Diagrams")
P("Key UML models for the system:")
TBL(["Diagram", "Purpose"], [
    ("Class Diagram", "Models users, patients, doctors, appointments, camps, and notifications."),
    ("Sequence Diagram", "Shows the appointment booking flow between patient, system, and doctor."),
    ("Activity Diagram", "Illustrates the health camp registration and attendance process."),
    ("State Diagram", "Models appointment status transitions (pending, confirmed, completed, cancelled)."),
], [1.5*inch, 5.1*inch])

CHAPTER(16, "Technology Stack")
TBL(["Layer", "Technology", "Version"], [
    ("Backend", "Django", "6.1.3"),
    ("Language", "Python", "3.13.9"),
    ("API Framework", "Django REST Framework", "3.18.3"),
    ("Database", "MongoDB", "9.0"),
    ("Database Driver", "PyMongo", "4.20.2"),
    ("Frontend", "HTML5 / CSS3 / JavaScript", "\u2014"),
    ("Design System", "Custom Apple-inspired CSS", "\u2014"),
    ("Icons", "Font Awesome", "6.5.0"),
    ("Containerization", "Docker / Docker Compose", "\u2014"),
    ("PDF Generation", "reportlab", "5.1.3"),
    ("Documents", "python-docx / python-pptx", "1.2.0 / 1.0.2"),
    ("Testing", "Django Test Framework", "\u2014"),
], [1.5*inch, 2.1*inch, 1.4*inch])

CHAPTER(17, "Frontend Implementation")
P("The frontend uses Django templates with a custom Apple-inspired design system. Key characteristics:")
B("Minimalist interface with white and soft-neutral backgrounds.")
B("Healthcare blue (#0A6EBD) and green (#30C75E) accent colors.")
B("Premium dashboard cards, modern data tables, and elegant forms/modals.")
B("Responsive layouts for mobile, tablet, and desktop.")
B("Smooth transitions, excellent empty states, and loading states.")
P("All buttons and interactions are functional, backed by Django views and MongoDB data.")

CHAPTER(18, "Backend Implementation")
P("The backend is implemented in Django 6.1 with Python 3.13. Since Django's standard ORM does "
  "not support MongoDB natively, PyMongo is used with a clean repository/service architecture. "
  "Each domain module has its own repository class handling MongoDB CRUD operations and a service "
  "class coordinating business logic. Django REST Framework provides secure API endpoints. Django's "
  "template engine renders server-side pages.")

CHAPTER(19, "MongoDB Implementation")
P("MongoDB 9.0 serves as the primary document database. Data is organized into collections: users, "
  "patients, doctors, appointments, health_camps, camp_registrations, notifications, and "
  "doctor_schedules. Indexes are created on high-cardinality and frequently queried fields. A "
  "partial unique index on (doctor_id, appointment_date, appointment_time) for pending/confirmed "
  "statuses prevents double-booking. Connection pooling and timeouts are configured via the "
  "MONGODB_URI environment variable.")

CHAPTER(20, "Authentication and Security")
P("Authentication uses bcrypt for password hashing. Sessions are managed via Django's session "
  "framework with secure cookies. Role-based access control restricts views through a custom "
  "RoleMiddleware and role_required decorator. Passwords are never stored in plaintext. Environment "
  "variables (via .env) hold secrets; .env files are excluded from version control via .gitignore. "
  "Input validation is performed on all forms.")

CHAPTER(21, "Docker Implementation")
P("The application is containerized with Docker and orchestrated via Docker Compose. The backend "
  "Dockerfile uses Python 3.13 slim, installs dependencies, and runs as a non-root user. "
  "docker-compose.yml defines two services: Django (backend) and MongoDB, with health checks, "
  "named volume for MongoDB persistence, and an internal network. The application starts with "
  "`docker compose up --build` and is accessible at http://localhost:8080.")

CHAPTER(22, "Testing and Results")
P("21 test cases were implemented and all pass:")
TBL(["Test Area", "Test Cases", "Status"], [
    ("Authentication", "Login page, register, login with valid/invalid credentials", "Pass"),
    ("Authorization", "Role-based access to protected routes", "Pass"),
    ("Patient Registration", "Register new patient; verify in database", "Pass"),
    ("Doctor Registration", "Register new doctor; verify in database", "Pass"),
    ("Appointment Booking", "Book appointment; redirect to detail", "Pass"),
    ("Appointment Conflict Prevention", "Double-booking prevented (count == 1)", "Pass"),
    ("Appointment Cancellation", "Cancel appointment; status = cancelled", "Pass"),
    ("Health Camp Registration", "Register for camp; verify registration", "Pass"),
    ("Dashboard Statistics", "Dashboard loads with real statistics", "Pass"),
    ("API Validation", "CSV and PDF report export", "Pass"),
], [1.7*inch, 3.3*inch, 1.0*inch])
P("Test results were captured during execution. All 21 test cases passed (100%). Known defects "
  "identified during final QA—including malformed template block tags, namespaced URL redirects, "
  "camp detail 500 errors, missing bcrypt dependency, missing frontend volume mount, port binding "
  "conflicts, conditional Sign Out visibility, patient selection in appointment booking, doctor "
  "availability messaging, and permission restrictions—were all resolved.", "caption")

CHAPTER(23, "Screenshots of the Real Application")
P("The following screenshots were captured from the running application (localhost:8000) using a "
  "headless browser. They demonstrate real, functional pages\u2014not mockups.")
screenshot_captions = [
    ("01_dashboard.png", "Dashboard with statistics and recent activities."),
    ("02_doctors.png", "Doctors listing with search and specialization filter."),
    ("03_patients.png", "Patients listing with search and pagination."),
    ("04_appointments.png", "Appointments listing with status filter and actions."),
    ("05_camps.png", "Health camps listing with status filter."),
    ("06_book_appointment.png", "Appointment booking with doctor, date, and time-slot selection."),
    ("07_reports.png", "Reports page with PDF and CSV export options."),
    ("08_notifications.png", "Notifications listing with mark-as-read actions."),
    ("09_doctor_detail.png", "Doctor profile detail with weekly schedule."),
    ("10_patient_detail.png", "Patient profile detail with appointment history."),
    ("11_camp_detail.png", "Health camp detail with registrations and attendance."),
]
for fname, caption in screenshot_captions:
    fpath = os.path.join(SCREENSHOTS, fname)
    IMG(fpath, caption=caption)

CHAPTER(24, "GitHub Implementation and Collaboration")
P("The project is prepared for publication on GitHub at "
  "`community-healthcare-appointment-management-portal`. The repository includes all source code, "
  "README.md, Docker configuration, tests, documentation, screenshots, the academic report "
  "(.docx/.pdf), and the presentation (.pptx). A .gitignore excludes .env files, secrets, and "
  "Python cache files. Each of the four students (MICHAELA, LAKSHMI, KAVYA, SINCHANA) will create "
  "their own GitHub account and contribute via branches and pull requests.")

CHAPTER(25, "Advantages")
B("Eliminates manual, paper-based appointment and camp management.")
B("Prevents scheduling conflicts with automatic double-booking prevention.")
B("Role-based access control protects sensitive patient data.")
B("Real-time dashboard provides actionable statistics.")
B("PDF/CSV reports simplify administrative reporting.")
B("Docker Compose enables one-command local deployment.")
B("Responsive, premium UI works on desktop, tablet, and mobile.")

CHAPTER(26, "Limitations")
B("No real-time video consultations.")
B("No integration with external hospital management systems.")
B("No native mobile applications.")
B("Single-tenant local deployment (no multi-tenant SaaS).")
B("Demonstration data is fictitious; no real patient information is used.")

CHAPTER(27, "Future Enhancements")
B("Add real-time video consultation module.")
B("Integrate SMS/email notification gateway.")
B("Develop native mobile applications (React Native / Flutter).")
B("Add multi-tenancy for multiple clinics.")
B("Integrate with payment gateway for consultation fees.")
B("Add AI-based doctor recommendation based on symptoms.")

CHAPTER(28, "Conclusion")
P("The Community Healthcare Appointment and Health Camp Management Portal delivers a complete, "
  "functional, and professional full-stack solution for managing healthcare appointments and "
  "community health camps. With role-based access control, secure authentication, double-booking "
  "prevention, real-time dashboards, PDF/CSV reporting, and Dockerized deployment, the system "
  "addresses the key pain points of manual community healthcare management. The premium "
  "Apple-inspired frontend ensures a modern user experience, while the MongoDB-backed Django "
  "architecture provides scalability and maintainability. The project satisfies its stated "
  "objectives and is ready for academic presentation and demonstration.")

CHAPTER(29, "References")
refs = [
    "[1] Django Documentation, https://docs.djangoproject.com/en/6.1/",
    "[2] Django REST Framework Documentation, https://www.django-rest-framework.org/",
    "[3] MongoDB Documentation, https://www.mongodb.com/docs/",
    "[4] PyMongo Documentation, https://pymongo.readthedocs.io/",
    "[5] Docker Documentation, https://docs.docker.com/",
    "[6] Docker Compose Documentation, https://docs.docker.com/compose/",
    "[7] python-docx Documentation, https://python-docx.readthedocs.io/",
    "[8] python-pptx Documentation, https://python-pptx.readthedocs.io/",
    "[9] reportlab Documentation, https://www.reportlab.com/docs/",
    "[10] Font Awesome Icons, https://fontawesome.com/",
]
for r in refs:
    story.append(Paragraph(r, styles["body"]))
    story.append(Spacer(1, 2))

CHAPTER(30, "Appendix")
P("A. Demo Login Credentials (fictitious demonstration data):")
TBL(["Role", "Email", "Password"], [
    ("Admin", "admin@healthcare.demo", "AdminPass123!"),
    ("Receptionist", "reception@healthcare.demo", "RecPass123!"),
    ("Doctor", "dr.smith@healthcare.demo", "DocPass123!"),
    ("Patient", "alice.johnson@demo.com", "PatientPass123!"),
    ("Health Camp Coordinator", "camps@healthcare.demo", "CampPass123!"),
], [1.5*inch, 2.5*inch, 1.8*inch])
story.append(Spacer(1, 6))
P("B. Docker Compose Startup:")
P("docker compose up --build", styles["body"])
P("Then access http://localhost:8080", styles["body"])
story.append(Spacer(1, 6))
P("C. Test Command:")
P("python manage.py test accounts patients doctors appointments camps dashboard reports", styles["body"])

doc.build(story)
print("PDF saved to", OUT)
print("Total flowables:", len(story))

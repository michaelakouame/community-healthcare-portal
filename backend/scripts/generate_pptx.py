import os, sys, django
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "healthcare_portal.settings")
django.setup()
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

OUT = "/Users/umbaconsultingengineers/Downloads/community-healthcare-portal/presentation/project-presentation.pptx"
SCREENSHOTS = "/Users/umbaconsultingengineers/Downloads/community-healthcare-portal/screenshots"

PRIMARY = RGBColor(0x0A, 0x6E, 0xBD)
DARK = RGBColor(0x1D, 0x1D, 0x1F)
GRAY = RGBColor(0x86, 0x86, 0x8B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xF5, 0xF5, 0xF7)
GREEN = RGBColor(0x30, 0xC7, 0x5E)
LIGHT_BLUE = RGBColor(0xCF, 0xE7, 0xF6)
PALE_BLUE = RGBColor(0xE3, 0xEE, 0xF8)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]

def add_slide():
    return prs.slides.add_slide(BLANK)

def rect(slide, x, y, w, h, fill, line=None):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    shp.fill.solid()
    shp.fill.fore_color.rgb = fill
    if line is None:
        shp.line.fill.background()
    else:
        shp.line.color.rgb = line
        shp.line.width = Pt(1)
    shp.shadow.inherit = False
    return shp

def text(slide, x, y, w, h, runs, size=18, color=DARK, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, font="Calibri", line_spacing=1.0):
    if isinstance(runs, str):
        runs = [(runs, {})]
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    first = True
    for rtext, rfmt in runs:
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()
        p.alignment = rfmt.get("align", align)
        p.line_spacing = rfmt.get("line_spacing", line_spacing)
        r = p.add_run()
        r.text = rtext
        r.font.size = Pt(rfmt.get("size", size))
        r.font.color.rgb = rfmt.get("color", color)
        r.font.bold = rfmt.get("bold", bold)
        r.font.name = rfmt.get("font", font)
        r.font.italic = rfmt.get("italic", False)
    return tb

def bullets(slide, x, y, w, h, items, size=16, color=DARK, bold=False, space_after=8):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    for item in items:
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()
        p.space_after = Pt(space_after)
        r = p.add_run()
        r.text = "\u2022  " + item
        r.font.size = Pt(size)
        r.font.color.rgb = color
        r.font.bold = bold
        r.font.name = "Calibri"
    return tb

def footer(slide, page_num):
    rect(slide, 0, SH - Inches(0.35), SW, Inches(0.35), LIGHT)
    text(slide, Inches(0.5), SH - Inches(0.32), Inches(9), Inches(0.3),
         "Community Healthcare Portal  |  THE A-TEAM", size=9, color=GRAY)
    text(slide, SW - Inches(1.5), SH - Inches(0.32), Inches(1), Inches(0.3),
         str(page_num), size=9, color=GRAY, align=PP_ALIGN.RIGHT)

def header_bar(slide, title, subtitle=None):
    rect(slide, 0, 0, SW, Inches(1.15), PRIMARY)
    text(slide, Inches(0.6), Inches(0.2), SW - Inches(1.2), Inches(0.6),
         title, size=27, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    if subtitle:
        text(slide, Inches(0.6), Inches(0.72), SW - Inches(1.2), Inches(0.4),
             subtitle, size=13, color=LIGHT_BLUE, anchor=MSO_ANCHOR.MIDDLE)

def add_img(slide, path, x, y, w=None, h=None):
    if not os.path.exists(path):
        return None
    return slide.shapes.add_picture(path, x, y, width=w, height=h)

# Slide 1: Title
s = add_slide()
rect(s, 0, 0, SW, SH, WHITE)
rect(s, 0, 0, SW, Inches(0.12), PRIMARY)
rect(s, 0, Inches(1.6), Inches(4.2), SH - Inches(1.6), LIGHT)
text(s, Inches(0.5), Inches(2.0), Inches(3.4), Inches(1.2),
     "COMMUNITY HEALTHCARE", size=30, color=PRIMARY, bold=True)
text(s, Inches(0.5), Inches(3.1), Inches(3.4), Inches(0.7),
     "APPOINTMENT AND HEALTH CAMP", size=30, color=PRIMARY, bold=True)
text(s, Inches(0.5), Inches(3.75), Inches(3.4), Inches(0.7),
     "MANAGEMENT PORTAL", size=30, color=PRIMARY, bold=True)
text(s, Inches(5.2), Inches(1.9), Inches(7.6), Inches(1.0),
     "Community Healthcare Appointment and Health Camp Management Portal",
     size=24, color=DARK, bold=True)
text(s, Inches(5.2), Inches(3.0), Inches(7.6), Inches(0.6),
     "A Premium Full-Stack Web Application for Community Healthcare Delivery",
     size=15, color=GRAY)
text(s, Inches(5.2), Inches(4.3), Inches(7.6), Inches(0.4),
     "Team: THE A-TEAM", size=16, color=PRIMARY, bold=True)
team = [("MICHAELA", "R26DG013"), ("LAKSHMI", "R26DG014"),
        ("KAVYA", "R26DG005"), ("SINCHANA", "R26DG024")]
ty = Inches(4.85)
for name, reg in team:
    text(s, Inches(5.4), ty, Inches(3.0), Inches(0.35), name, size=14, color=DARK, bold=True)
    text(s, Inches(8.6), ty, Inches(1.6), Inches(0.35), reg, size=12, color=GRAY)
    ty += Inches(0.42)
text(s, Inches(5.2), Inches(6.9), Inches(7.6), Inches(0.4),
     [("Academic Project Presentation", {"size": 12, "color": GRAY, "italic": True})])
footer(s, 1)

# Slide 2: Team Introduction
s = add_slide()
header_bar(s, "Team Introduction", "THE A-TEAM — Community Healthcare Portal")
team_data = [
    ("MICHAELA", "R26DG013", "Project Lead · Authentication & Authorization · Docker Deployment"),
    ("LAKSHMI", "R26DG014", "Frontend UI/UX Design · Apple-Inspired Interface · Responsive Layouts"),
    ("KAVYA", "R26DG005", "Backend API Development · Django REST Framework · Appointment Module"),
    ("SINCHANA", "R26DG024", "MongoDB Database Design · Health Camp Module · Reporting & Documentation"),
]
y = Inches(1.7)
for name, reg, role in team_data:
    rect(s, Inches(0.7), y, Inches(11.9), Inches(1.0), LIGHT)
    rect(s, Inches(0.7), y, Inches(0.08), Inches(1.0), PRIMARY)
    text(s, Inches(1.0), y + Inches(0.15), Inches(2.5), Inches(0.7), name, size=20, color=PRIMARY, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(3.7), y + Inches(0.12), Inches(1.5), Inches(0.4), reg, size=13, color=GRAY, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(5.4), y + Inches(0.15), Inches(7.0), Inches(0.7), role, size=13, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    y += Inches(1.18)
footer(s, 2)

# Slide 3: Problem Statement
s = add_slide()
header_bar(s, "Problem Statement", "Challenges in Community Healthcare Management")
bullets(s, Inches(0.8), Inches(1.8), Inches(11.8), Inches(4.5), [
    "Manual appointment booking leads to double-booking and scheduling conflicts.",
    "Patient records scattered across paper files, making retrieval slow and error-prone.",
    "Health camp registration and attendance tracked manually on paper sheets.",
    "No centralized dashboard to view real-time statistics (patients, doctors, appointments, camps).",
    "Lack of role-based access control exposes sensitive patient data.",
    "No automated notifications or reminders for appointments and camps.",
], size=16, space_after=14)
footer(s, 3)

# Slide 4: Project Objectives
s = add_slide()
header_bar(s, "Project Objectives", "Goals of the Community Healthcare Portal")
objs = [
    "Role-based healthcare portal for appointments and health camps",
    "Secure authentication with password hashing and protected routes",
    "Appointment booking with double-booking prevention",
    "Health camp creation, registration, and attendance tracking",
    "Dashboard with real-time statistics and charts",
    "PDF and CSV report export for patients, doctors, appointments, camps",
    "Dockerized deployment with Docker Compose",
]
y = Inches(1.7)
for i, obj in enumerate(objs, 1):
    rect(s, Inches(0.7), y, Inches(0.5), Inches(0.5), PRIMARY)
    text(s, Inches(0.7), y, Inches(0.5), Inches(0.5), str(i), size=16, color=WHITE, bold=True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(1.4), y + Inches(0.08), Inches(11.2), Inches(0.4), obj, size=15, color=DARK,
         anchor=MSO_ANCHOR.MIDDLE)
    y += Inches(0.72)
footer(s, 4)

# Slide 5: Proposed Solution
s = add_slide()
header_bar(s, "Proposed Solution", "A Unified Digital Healthcare Platform")
bullets(s, Inches(0.8), Inches(1.8), Inches(11.8), Inches(4.8), [
    "Web-based portal digitizing appointment scheduling, patient records, and health camp management.",
    "Role-based dashboards: Admin, Doctor, Receptionist, Patient, Health Camp Coordinator.",
    "Online appointment booking with automatic double-booking prevention.",
    "Health camps with capacity limits; digital registration and attendance tracking.",
    "Real-time dashboard with statistics and recent activities.",
    "PDF and CSV report export for all modules.",
    "Containerized with Django + MongoDB via Docker Compose for reliable local deployment.",
], size=15, space_after=12)
footer(s, 5)

# Slide 6: Main Features
s = add_slide()
header_bar(s, "Main Application Features", "Core Modules")
features = [
    ("Authentication", "Secure login/logout, registration, bcrypt password hashing, role-based access"),
    ("Patient Management", "Register, update, view profiles, store medical history & appointment history"),
    ("Doctor Management", "Registration, profiles, specializations, availability schedules, doctor dashboard"),
    ("Appointment Mgmt", "Book, view doctors, select dates/times, reschedule, cancel, track status"),
    ("Health Camp Mgmt", "Create/edit camps, set dates/locations, register patients, assign doctors, track attendance"),
    ("Dashboard", "Total patients, doctors, appointments, upcoming/completed appointments, active camps, charts"),
    ("Notifications", "Appointment confirmations, cancellations, reminders, notification history"),
    ("Reporting", "Patient, appointment, doctor, health camp reports — PDF and CSV export"),
]
positions = [(0.7, 1.7), (6.9, 1.7), (0.7, 3.35), (6.9, 3.35), (0.7, 5.0), (6.9, 5.0)]
for (title, desc), (x, y) in zip(features, positions):
    rect(s, Inches(x), y, Inches(5.85), Inches(1.45), LIGHT)
    rect(s, Inches(x), y, Inches(0.08), Inches(1.45), PRIMARY)
    text(s, Inches(x + 0.2), y + Inches(0.08), Inches(5.4), Inches(0.35), title, size=14, color=PRIMARY, bold=True)
    text(s, Inches(x + 0.2), y + Inches(0.42), Inches(5.4), Inches(1.0), desc, size=11, color=DARK)
footer(s, 6)

# Slide 7: System Architecture
s = add_slide()
header_bar(s, "System Architecture", "Three-Tier Architecture")
tiers = [
    ("Presentation Tier", "HTML5 / CSS3 / JavaScript frontend with Django templates, rendered in the browser", GREEN),
    ("Application Tier", "Django 6.1 + Python 3.13; business logic, authentication, REST APIs via Django REST Framework", PRIMARY),
    ("Data Tier", "MongoDB 9.0 document database via PyMongo; clean repository/service architecture", RGBColor(0x6B, 0x5B, 0xF5)),
]
x = Inches(0.7)
for title, desc, color in tiers:
    rect(s, x, Inches(1.7), Inches(3.9), Inches(3.2), WHITE, line=color)
    rect(s, x, Inches(1.7), Inches(3.9), Inches(0.55), color)
    text(s, x + Inches(0.15), Inches(1.75), Inches(3.6), Inches(0.45), title, size=14, color=WHITE, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x + Inches(0.15), Inches(2.4), Inches(3.6), Inches(2.4), desc, size=11.5, color=DARK)
    x += Inches(4.15)
text(s, Inches(0.7), Inches(5.2), Inches(11.9), Inches(0.8),
     "Docker Compose orchestrates Django + MongoDB with health checks, named volume for persistence, and internal network.",
     size=13, color=GRAY, align=PP_ALIGN.CENTER)
footer(s, 7)

# Slide 8: Technology Stack
s = add_slide()
header_bar(s, "Technology Stack", "Tools and Technologies Used")
stack = [
    ("Backend", "Django 6.1.3"),
    ("Language", "Python 3.13.9"),
    ("API Framework", "Django REST Framework 3.18.3"),
    ("Database", "MongoDB 9.0"),
    ("DB Driver", "PyMongo 4.20.2"),
    ("Frontend", "HTML5 / CSS3 / JavaScript"),
    ("Design", "Apple-Inspired Custom CSS"),
    ("Icons", "Font Awesome 6.5.0"),
    ("DevOps", "Docker / Docker Compose"),
    ("PDF Gen", "reportlab 5.1.3"),
    ("Docs", "python-docx / python-pptx"),
    ("Testing", "Django Test Framework"),
]
x = Inches(0.7)
y = Inches(1.7)
for i, (layer, tech) in enumerate(stack):
    col = i % 3
    row = i // 3
    bx = Inches(x + col * 4.15)
    by = Inches(y + row * 1.05)
    rect(s, bx, by, Inches(3.95), Inches(0.9), LIGHT)
    rect(s, bx, by, Inches(0.08), Inches(0.9), PRIMARY)
    text(s, bx + Inches(0.2), by + Inches(0.08), Inches(1.5), Inches(0.3), layer, size=11, color=PRIMARY, bold=True)
    text(s, bx + Inches(1.75), by + Inches(0.08), Inches(2.0), Inches(0.7), tech, size=12, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
footer(s, 8)

# Slide 9: Database Architecture
s = add_slide()
header_bar(s, "Database Architecture", "MongoDB Collections")
db_tbl = [
    ("users", "Authentication & roles", "email, username, password_hash, role"),
    ("patients", "Patient records", "patient_id, name, gender, blood_group"),
    ("doctors", "Doctor profiles", "doctor_id, specialization, qualification"),
    ("appointments", "Appointment bookings", "patient_id, doctor_id, date, time, status"),
    ("health_camps", "Health camp details", "camp_id, name, location, date, capacity"),
    ("camp_registrations", "Camp registrations", "camp_id, patient_id, attended"),
    ("notifications", "User notifications", "user_id, title, message, is_read"),
    ("doctor_schedules", "Doctor availability", "doctor_id, day, start_time, end_time"),
]
y = Inches(1.7)
text(s, Inches(0.7), y, Inches(3), Inches(0.4), "Collection", size=13, color=PRIMARY, bold=True)
text(s, Inches(4.0), y, Inches(4.5), Inches(0.4), "Description", size=13, color=PRIMARY, bold=True)
text(s, Inches(8.8), y, Inches(3.8), Inches(0.4), "Key Fields", size=13, color=PRIMARY, bold=True)
y += Inches(0.5)
for coll, desc, fields in db_tbl:
    rect(s, Inches(0.7), y, Inches(11.9), Inches(0.5), LIGHT if y == Inches(2.2) else WHITE)
    text(s, Inches(0.9), y + Inches(0.08), Inches(2.6), Inches(0.35), coll, size=11.5, color=DARK, bold=True, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(4.0), y + Inches(0.08), Inches(4.5), Inches(0.35), desc, size=11.5, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(8.8), y + Inches(0.08), Inches(3.6), Inches(0.35), fields, size=10.5, color=GRAY, anchor=MSO_ANCHOR.MIDDLE)
    y += Inches(0.55)
footer(s, 9)

# Slide 10: Appointment Workflow
s = add_slide()
header_bar(s, "Appointment Management Workflow", "Patient Booking Flow")
steps = [
    ("1", 'Patient logs in and selects "Book Appointment"'),
    ("2", "Patient chooses a doctor and date"),
    ("3", "System displays available time slots (conflict-free)"),
    ("4", "Patient selects a time slot and submits reason"),
    ("5", "System prevents double-booking; creates appointment"),
    ("6", "Confirmation notification sent to patient"),
]
y = Inches(1.8)
for i, (num, desc) in enumerate(steps):
    rect(s, Inches(0.7), y, Inches(2.0), Inches(0.75), PRIMARY)
    text(s, Inches(0.7), y, Inches(2.0), Inches(0.75), num, size=20, color=WHITE, bold=True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(2.9), y + Inches(0.08), Inches(9.6), Inches(0.6), desc, size=13, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    if i < len(steps) - 1:
        text(s, Inches(2.85), y + Inches(0.25), Inches(0.3), Inches(0.3), "\u2192", size=14, color=GRAY, bold=True)
    y += Inches(0.95)
footer(s, 10)

# Slide 11: Health Camp Workflow
s = add_slide()
header_bar(s, "Health Camp Management Workflow", "Camp Creation & Registration")
steps2 = [
    ("1", "Coordinator creates a health camp (date, location, capacity, doctors)"),
    ("2", "Camp published; patients browse upcoming camps"),
    ("3", "Patient registers for a camp (capacity enforced)"),
    ("4", "Registration confirmed; count incremented"),
    ("5", "Coordinator marks attendance (check-in / check-out)"),
    ("6", "Camp participation report generated (PDF/CSV)"),
]
y = Inches(1.8)
for i, (num, desc) in enumerate(steps2):
    rect(s, Inches(0.7), y, Inches(2.0), Inches(0.75), GREEN)
    text(s, Inches(0.7), y, Inches(2.0), Inches(0.75), num, size=20, color=WHITE, bold=True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(2.9), y + Inches(0.08), Inches(9.6), Inches(0.6), desc, size=13, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    if i < len(steps2) - 1:
        text(s, Inches(2.85), y + Inches(0.25), Inches(0.3), Inches(0.3), "\u2192", size=14, color=GRAY, bold=True)
    y += Inches(0.95)
footer(s, 11)

# Slide 12: Application Screenshots
s = add_slide()
header_bar(s, "Application Screenshots", "Real Application Interface")
add_img(s, os.path.join(SCREENSHOTS, "01_dashboard.png"), Inches(0.5), Inches(1.7), w=Inches(6.0))
text(s, Inches(0.5), Inches(6.5), Inches(6.0), Inches(0.3), "Patient Dashboard", size=11, color=GRAY, align=PP_ALIGN.CENTER)
add_img(s, os.path.join(SCREENSHOTS, "02_doctors.png"), Inches(6.8), Inches(1.7), w=Inches(6.0))
text(s, Inches(6.8), Inches(6.5), Inches(6.0), Inches(0.3), "Doctors Listing", size=11, color=GRAY, align=PP_ALIGN.CENTER)
footer(s, 12)

# Slide 13: Docker & Deployment
s = add_slide()
header_bar(s, "Docker & Deployment", "Containerized with Docker Compose")
bullets(s, Inches(0.8), Inches(1.8), Inches(11.8), Inches(3.5), [
    "Backend Dockerfile: Python 3.13 slim, non-root user, installs dependencies",
    "docker-compose.yml: Django + MongoDB services with health checks",
    "Named volume for MongoDB persistent storage",
    "Internal network between Django and MongoDB",
    "Start with: docker compose up --build",
    "Access at: http://localhost:8080",
], size=14, space_after=10)
rect(s, Inches(0.7), Inches(5.1), Inches(11.9), Inches(1.3), LIGHT)
text(s, Inches(1.0), Inches(5.25), Inches(11.3), Inches(1.0),
     "Demo Credentials (fictitious):\n"
     "Admin: admin@healthcare.demo / AdminPass123!\n"
     "Patient: alice.johnson@demo.com / PatientPass123!\n"
     "Doctor: dr.smith@healthcare.demo / DocPass123!",
     size=12, color=DARK)
footer(s, 13)

# Slide 14: Testing & Results
s = add_slide()
header_bar(s, "Testing and Results", "21 Test Cases — All Passing")
test_data = [
    ("Authentication", "Login page, register, valid/invalid credentials", "Pass"),
    ("Authorization", "Role-based access to protected routes", "Pass"),
    ("Patient Registration", "Register new patient; verify in database", "Pass"),
    ("Doctor Registration", "Register new doctor; verify in database", "Pass"),
    ("Appointment Booking", "Book appointment; redirect to detail", "Pass"),
    ("Conflict Prevention", "Double-booking prevented (count == 1)", "Pass"),
    ("Appointment Cancellation", "Cancel appointment; status = cancelled", "Pass"),
    ("Camp Registration", "Register for camp; verify registration", "Pass"),
    ("Dashboard Statistics", "Dashboard loads with real statistics", "Pass"),
    ("API Validation", "CSV and PDF report export", "Pass"),
]
y = Inches(1.7)
text(s, Inches(0.7), y, Inches(3.5), Inches(0.4), "Test Area", size=13, color=PRIMARY, bold=True)
text(s, Inches(4.5), y, Inches(6.0), Inches(0.4), "Test Cases", size=13, color=PRIMARY, bold=True)
text(s, Inches(10.8), y, Inches(1.8), Inches(0.4), "Status", size=13, color=PRIMARY, bold=True)
y += Inches(0.5)
for area, desc, status in test_data:
    rect(s, Inches(0.7), y, Inches(11.9), Inches(0.42), LIGHT if test_data.index((area, desc, status)) % 2 == 0 else WHITE)
    text(s, Inches(0.9), y + Inches(0.05), Inches(3.2), Inches(0.32), area, size=10.5, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(4.5), y + Inches(0.05), Inches(6.2), Inches(0.32), desc, size=10.5, color=DARK, anchor=MSO_ANCHOR.MIDDLE)
    text(s, Inches(10.8), y + Inches(0.05), Inches(1.8), Inches(0.32), status, size=10.5, color=GREEN, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    y += Inches(0.47)
footer(s, 14)

# Slide 15: Conclusion & Q&A
s = add_slide()
rect(s, 0, 0, SW, SH, PRIMARY)
rect(s, 0, 0, SW, Inches(0.12), WHITE)
text(s, Inches(0.7), Inches(1.5), Inches(11.9), Inches(1.0),
     "Conclusion and Q&A", size=36, color=WHITE, bold=True)
text(s, Inches(0.7), Inches(2.8), Inches(11.9), Inches(0.8),
     "The Community Healthcare Appointment and Health Camp Management Portal delivers a complete, "
     "functional, full-stack solution for managing healthcare appointments and community health camps.",
     size=16, color=LIGHT_BLUE)
text(s, Inches(0.7), Inches(3.8), Inches(11.9), Inches(1.2),
     "Key strengths: Role-based access control · Secure authentication · Double-booking prevention "
     "· Real-time dashboard · PDF/CSV reporting · Dockerized deployment · Premium Apple-inspired UI",
     size=14, color=PALE_BLUE)
text(s, Inches(0.7), Inches(5.6), Inches(11.9), Inches(0.8),
     "Thank you — Questions & Discussion", size=20, color=WHITE, bold=True)
footer(s, 15)

prs.save(OUT)
print("PPTX saved to", OUT)

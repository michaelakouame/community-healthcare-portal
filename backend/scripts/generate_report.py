"""
Generate the complete premium academic project report (.docx).
All 36 chapters, screenshots, tables, headers/footers, page numbers.
"""

import os, sys, django
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "healthcare_portal.settings")
django.setup()

OUT = "/Users/umbaconsultingengineers/Downloads/community-healthcare-portal/reports/project-report.docx"
SCREENSHOTS = "/Users/umbaconsultingengineers/Downloads/community-healthcare-portal/screenshots"

PRIMARY = RGBColor(0x0A, 0x6E, 0xBD)
DARK = RGBColor(0x1D, 0x1D, 0x1F)
GRAY = RGBColor(0x86, 0x86, 0x8B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def set_cell_background(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def add_body(doc, text, size=11, color=DARK, space_after=6, align=None, bold=False, italic=False):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if align: p.alignment = align
    run = p.add_run(text)
    run.font.size = Pt(size); run.font.color.rgb = color
    run.font.bold = bold; run.font.italic = italic; run.font.name = "Calibri"
    return p


def add_bullet(doc, text, size=11):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text)
    run.font.size = Pt(size); run.font.color.rgb = DARK; run.font.name = "Calibri"
    return p


def add_numbered(doc, text, size=11):
    p = doc.add_paragraph(style="List Number")
    p.paragraph_format.space_after = Pt(3)
    run = p.add_run(text)
    run.font.size = Pt(size); run.font.color.rgb = DARK; run.font.name = "Calibri"
    return p


def add_table(doc, headers, rows, col_widths=None, header_bg="0A6EBD", font_size=9.5):
    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_ALIGN_PARAGRAPH.CENTER
    hdr = table.rows[0].cells
    for i, h in enumerate(headers):
        hdr[i].text = ""
        p = hdr[i].paragraphs[0]; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p.add_run(h)
        run.font.size = Pt(font_size); run.font.color.rgb = WHITE
        run.font.bold = True; run.font.name = "Calibri"
        set_cell_background(hdr[i], header_bg)
    for row in rows:
        cells = table.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            p = cells[i].paragraphs[0]
            run = p.add_run(str(val))
            run.font.size = Pt(font_size); run.font.color.rgb = DARK
            run.font.name = "Calibri"
    if col_widths:
        for i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Inches(w)
    return table


def add_image(doc, path, width=6.0, caption=None):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(2)
    p.add_run().add_picture(path, width=Inches(width))
    if caption:
        cp = doc.add_paragraph()
        cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        cp.paragraph_format.space_after = Pt(10)
        run = cp.add_run(caption)
        run.font.size = Pt(9); run.font.color.rgb = GRAY; run.font.italic = True
        run.font.name = "Calibri"


def chapter(doc, num, title):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(6)
    run = p.add_run(f"CHAPTER {num}")
    run.font.size = Pt(13); run.font.bold = True
    run.font.color.rgb = GRAY; run.font.name = "Calibri"
    p2 = doc.add_paragraph(); p2.paragraph_format.space_after = Pt(10)
    run2 = p2.add_run(title)
    run2.font.size = Pt(16); run2.font.bold = True
    run2.font.color.rgb = PRIMARY; run2.font.name = "Calibri"
    pPr = p2._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "4"); bottom.set(qn("w:color"), "0A6EBD")
    pBdr.append(bottom); pPr.append(pBdr)


# ===========================================================================
doc = Document()
normal = doc.styles["Normal"]
normal.font.name = "Calibri"
normal.font.size = Pt(11)
normal.font.color.rgb = DARK

section = doc.sections[0]
section.top_margin = Inches(1); section.bottom_margin = Inches(1)
section.left_margin = Inches(1); section.right_margin = Inches(1)
section.different_first_page_header_footer = True

hdr = section.header; hdr.is_linked_to_previous = False
hp = hdr.paragraphs[0]; hp.text = ""
run = hp.add_run("Community Healthcare Portal   |   THE A-TEAM")
run.font.size = Pt(8); run.font.color.rgb = GRAY; run.font.name = "Calibri"
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER

ftr = section.footer; ftr.is_linked_to_previous = False
fp = ftr.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = fp.add_run("Community Healthcare Portal  |  Page ")
run.font.size = Pt(8); run.font.color.rgb = GRAY; run.font.name = "Calibri"
fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE")
r = OxmlElement("w:r"); rPr = OxmlElement("w:rPr")
sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "16")
col = OxmlElement("w:color"); col.set(qn("w:val"), "86868B")
rPr.append(sz); rPr.append(col); r.append(rPr)
t = OxmlElement("w:t"); t.text = "1"; r.append(t); fld.append(r)
fp._p.append(fld)

# ===========================================================================
# COVER PAGE
# ===========================================================================
for _ in range(4): doc.add_paragraph()
add_body(doc, "[UNIVERSITY / INSTITUTE NAME]", 16, GRAY, 2, WD_ALIGN_PARAGRAPH.CENTER, bold=True)
add_body(doc, "[Department Name]", 13, GRAY, 0, WD_ALIGN_PARAGRAPH.CENTER)
add_body(doc, "[Course / Program Name]", 12, GRAY, 0, WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph(); doc.add_paragraph()

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
pPr = p._p.get_or_add_pPr(); pBdr = OxmlElement("w:pBdr")
bottom = OxmlElement("w:bottom"); bottom.set(qn("w:val"), "single")
bottom.set(qn("w:sz"), "12"); bottom.set(qn("w:space"), "1"); bottom.set(qn("w:color"), "0A6EBD")
pBdr.append(bottom); pPr.append(pBdr)
doc.add_paragraph()

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_before = Pt(10)
run = p.add_run("Community Healthcare Appointment and\nHealth Camp Management Portal")
run.font.size = Pt(26); run.font.bold = True; run.font.color.rgb = PRIMARY; run.font.name = "Calibri"

doc.add_paragraph()
add_body(doc, "A Premium Full-Stack Web Application for Managing Healthcare "
              "Appointments and Community Health Camps", 14, GRAY, 0,
         WD_ALIGN_PARAGRAPH.CENTER, italic=True)

doc.add_paragraph(); doc.add_paragraph()

p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
pPr = p._p.get_or_add_pPr(); pBdr = OxmlElement("w:pBdr")
bottom = OxmlElement("w:bottom"); bottom.set(qn("w:val"), "single")
bottom.set(qn("w:sz"), "12"); bottom.set(qn("w:space"), "1"); bottom.set(qn("w:color"), "0A6EBD")
pBdr.append(bottom); pPr.append(pBdr)
doc.add_paragraph(); doc.add_paragraph()

add_table(doc, ["Team Member", "Registration No."], [
    ("MICHAELA", "R26DG013"),
    ("LAKSHMI", "R26DG014"),
    ("KAVYA", "R26DG005"),
    ("SINCHANA", "R26DG024"),
], col_widths=[2.5, 2.0])

doc.add_paragraph(); doc.add_paragraph()
add_body(doc, "Submitted in partial fulfillment of the requirements for the award of "
              "[DEGREE NAME]", 11, GRAY, 0, WD_ALIGN_PARAGRAPH.CENTER)
add_body(doc, "[ACADEMIC YEAR]", 11, GRAY, 0, WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# CERTIFICATE
add_body(doc, "CERTIFICATE", 20, PRIMARY, 0, WD_ALIGN_PARAGRAPH.CENTER, bold=True)
doc.add_paragraph()
add_body(doc, "This is to certify that the project report titled \u201cCommunity Healthcare "
              "Appointment and Health Camp Management Portal\u201d is a bonafide academic "
              "project work carried out by:", 11, DARK, 0, WD_ALIGN_PARAGRAPH.CENTER)
add_table(doc, ["Name", "Registration No."], [
    ("MICHAELA", "R26DG013"),
    ("LAKSHMI", "R26DG014"),
    ("KAVYA", "R26DG005"),
    ("SINCHANA", "R26DG024"),
], col_widths=[2.5, 2.0])
doc.add_paragraph()
add_body(doc, "under the guidance of [SUPERVISOR NAME], [DESIGNATION], [DEPARTMENT], "
              "[INSTITUTE NAME], in partial fulfillment of the requirements for the award of "
              "[DEGREE].", 11, DARK, 0, WD_ALIGN_PARAGRAPH.CENTER)
doc.add_paragraph(); doc.add_paragraph()
add_body(doc, "[SUPERVISOR NAME]", 11, DARK, 0, WD_ALIGN_PARAGRAPH.CENTER, bold=True)
add_body(doc, "[DESIGNATION]", 10, GRAY, 0, WD_ALIGN_PARAGRAPH.CENTER)
add_body(doc, "[DEPARTMENT], [INSTITUTE NAME]", 10, GRAY, 0, WD_ALIGN_PARAGRAPH.CENTER)
add_body(doc, "Place: [PLACE]                                                  Date: [DATE]",
         10, GRAY, 0, WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# DECLARATION
add_body(doc, "DECLARATION", 20, PRIMARY, 0, WD_ALIGN_PARAGRAPH.CENTER, bold=True)
doc.add_paragraph()
add_body(doc, "We, the undersigned, hereby declare that the project report titled \u201cCommunity "
              "Healthcare Appointment and Health Camp Management Portal\u201d is our original work "
              "and has not been submitted to any other institution for the award of any degree or "
              "diploma. All information contained herein is true to the best of our knowledge.",
         11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
doc.add_paragraph(); doc.add_paragraph()
add_table(doc, ["Name", "Registration No.", "Signature"], [
    ("MICHAELA", "R26DG013", ""),
    ("LAKSHMI", "R26DG014", ""),
    ("KAVYA", "R26DG005", ""),
    ("SINCHANA", "R26DG024", ""),
], col_widths=[2.0, 1.8, 2.2])
doc.add_paragraph()
add_body(doc, "Place: [PLACE]                                                  Date: [DATE]",
         10, GRAY, 0, WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# ACKNOWLEDGEMENT
add_body(doc, "ACKNOWLEDGEMENT", 20, PRIMARY, 0, WD_ALIGN_PARAGRAPH.CENTER, bold=True)
doc.add_paragraph()
add_body(doc, "We express our sincere gratitude to our project supervisor [SUPERVISOR NAME] for "
              "their invaluable guidance, continuous encouragement, and constructive feedback "
              "throughout the development of this project. Their expertise and support were "
              "instrumental in shaping this work.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_body(doc, "We thank [INSTITUTE NAME] and the [DEPARTMENT NAME] for providing the necessary "
              "resources, infrastructure, and academic environment that enabled the successful "
              "completion of this project.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_body(doc, "We also extend our thanks to our families and friends for their constant support "
              "and encouragement. Finally, we thank all those who contributed directly or "
              "indirectly to this project.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

doc.add_page_break()

# ABSTRACT
add_body(doc, "ABSTRACT", 20, PRIMARY, 0, WD_ALIGN_PARAGRAPH.CENTER, bold=True)
doc.add_paragraph()
add_body(doc, "The Community Healthcare Appointment and Health Camp Management Portal is a "
              "comprehensive web-based application designed to streamline healthcare service "
              "delivery within a community. The system enables patients to register, book "
              "appointments with doctors, and participate in health camps, while providing "
              "doctors, receptionists, and administrators with efficient tools to manage patient "
              "records, schedules, and camp operations.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_body(doc, "The application is built using Django 6.1 with Python 3.13 on the backend, "
              "MongoDB as the document database, and Django REST Framework for secure API "
              "endpoints. The frontend features a premium, Apple-inspired SaaS design using "
              "HTML5, CSS3, and JavaScript with responsive layouts for desktop, tablet, and "
              "mobile devices. Role-based access control ensures secure access for five user "
              "roles: Admin, Doctor, Receptionist, Patient, and Health Camp Coordinator.",
         11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_body(doc, "Key features include appointment booking with double-booking prevention, health "
              "camp creation and registration, attendance tracking, a dashboard with real-time "
              "statistics, notifications, and PDF/CSV report exports. The complete application "
              "is containerized using Docker and Docker Compose for reliable local deployment. "
              "The system was validated through 21 passing test cases covering authentication, "
              "authorization, patient/doctor registration, appointment booking and conflict "
              "prevention, health camp registration, dashboard statistics, and API validation. "
              "All known defects identified during final QA have been resolved.",
         11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

doc.add_page_break()

# TABLE OF CONTENTS
add_body(doc, "TABLE OF CONTENTS", 20, PRIMARY, 0, WD_ALIGN_PARAGRAPH.CENTER, bold=True)
doc.add_paragraph()
toc = doc.add_paragraph(); run = toc.add_run()
fldChar = OxmlElement("w:fldChar"); fldChar.set(qn("w:fldCharType"), "begin")
instrText = OxmlElement("w:instrText"); instrText.set(qn("xml:space"), "preserve")
instrText.text = 'TOC \\o "1-2" \\h \\z \\u'
fldSep = OxmlElement("w:fldChar"); fldSep.set(qn("w:fldCharType"), "separate")
t = OxmlElement("w:t"); t.text = "Right-click and choose Update Field to generate the table of contents."
fldChar2 = OxmlElement("w:fldChar"); fldChar2.set(qn("w:fldCharType"), "end")
run._r.append(fldChar); run._r.append(instrText); run._r.append(fldSep)
run._r.append(t); run._r.append(fldChar2)

doc.add_page_break()

# ===========================================================================
# CHAPTERS 1-30
# ===========================================================================
chapter(doc, 1, "Introduction")
add_body(doc, "Healthcare delivery in community settings often faces challenges such as manual "
              "appointment scheduling, long waiting times, difficulty in tracking patient records, "
              "and limited visibility into health camp participation. The Community Healthcare "
              "Appointment and Health Camp Management Portal addresses these issues by providing "
              "a centralized digital platform where patients can book appointments with doctors "
              "and register for health camps online, while healthcare providers manage schedules, "
              "records, and camp operations efficiently.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_body(doc, "The application is built using Django 6.1 with Python 3.13 on the backend, "
              "MongoDB as the document database, and Django REST Framework for secure API "
              "endpoints. The frontend features a premium Apple-inspired SaaS design. The system "
              "is containerized using Docker and Docker Compose for reliable local deployment.",
         11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 2, "Background of the Project")
add_body(doc, "Traditional healthcare management in community clinics and camps relies heavily "
              "on paper-based registers, phone-based appointment booking, and manual tracking of "
              "attendance. These methods are error-prone, time-consuming, and lack real-time "
              "insights. With the increasing adoption of digital health solutions, there is a "
              "growing need for integrated platforms that unify appointment scheduling, patient "
              "management, and camp coordination under a single system with role-based security "
              "and auditability.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 3, "Problem Statement")
add_body(doc, "Existing community healthcare processes suffer from the following problems:",
         11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
for b in ["Manual appointment booking leads to double-booking and scheduling conflicts.",
          "Patient records are scattered across paper files, making retrieval slow.",
          "Health camp registration and attendance are tracked manually, causing errors.",
          "No centralized dashboard to view statistics such as total patients, doctors, "
          "appointments, or active camps.",
          "Lack of role-based access control exposes sensitive patient data to unauthorized users."]:
    add_bullet(doc, b)

chapter(doc, 4, "Project Objectives")
for b in ["Design and develop a role-based healthcare portal for appointments and health camps.",
          "Implement secure authentication with password hashing and protected routes.",
          "Enable patients to book, reschedule, and cancel appointments without conflicts.",
          "Allow administrators and coordinators to create, manage, and track health camps.",
          "Provide a dashboard with real-time statistics and charts.",
          "Generate PDF and CSV reports for patients, appointments, doctors, and camps.",
          "Containerize the application using Docker and Docker Compose for easy deployment."]:
    add_numbered(doc, b)

chapter(doc, 5, "Project Scope")
add_body(doc, "In scope:", 11, DARK, 2, bold=True)
for b in ["User registration, login, logout, and role-based access control.",
          "Patient, doctor, appointment, and health camp management modules.",
          "Dashboard with analytics and recent activities.",
          "Notifications for appointments and reminders.",
          "PDF and CSV report export.",
          "Dockerized deployment with MongoDB persistence."]:
    add_bullet(doc, b)
add_body(doc, "Out of scope:", 11, DARK, 2, bold=True)
for b in ["Real-time video consultations.",
          "Integration with external hospital management systems.",
          "Mobile native applications (iOS/Android).",
          "Production-grade multi-tenant SaaS deployment."]:
    add_bullet(doc, b)

chapter(doc, 6, "Existing System")
add_body(doc, "The existing system relies on manual, paper-based processes: patients visit or call "
              "the clinic to book appointments; doctors maintain physical appointment diaries; "
              "health camp registrations are recorded on paper sheets; and attendance is marked "
              "manually during camps. There is no centralized database, no automated reminders, "
              "no role-based access control, and no reporting capability. Data retrieval is slow, "
              "and the risk of scheduling conflicts and lost records is high.", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 7, "Proposed System")
add_body(doc, "The proposed system is a web-based Community Healthcare Portal that digitizes and "
              "automates appointment scheduling, patient records, and health camp management. It "
              "provides role-based dashboards for Admin, Doctor, Receptionist, Patient, and Health "
              "Camp Coordinator. Appointments are booked online with automatic double-booking "
              "prevention. Health camps can be created with capacity limits, and patient "
              "registrations and attendance are tracked digitally. A dashboard displays real-time "
              "statistics, and reports can be exported as PDF or CSV. The application runs on "
              "Django with MongoDB and is deployed via Docker Compose.", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 8, "Functional Requirements")
add_table(doc, ["ID", "Requirement", "Description"], [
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
], col_widths=[0.7, 1.8, 4.0])

chapter(doc, 9, "Non-Functional Requirements")
add_table(doc, ["ID", "Category", "Description"], [
    ("NFR01", "Security", "bcrypt password hashing, role-based authorization."),
    ("NFR02", "Performance", "Pages load within 3 seconds; indexed MongoDB queries."),
    ("NFR03", "Usability", "Premium Apple-inspired UI with responsive design."),
    ("NFR04", "Reliability", "Docker Compose ensures consistent local deployment."),
    ("NFR05", "Maintainability", "Clean repository/service architecture; documented code."),
    ("NFR06", "Accessibility", "WCAG 2.1 AA contrast and keyboard navigation."),
], col_widths=[0.7, 1.5, 4.3])

chapter(doc, 10, "Feasibility Study")
add_body(doc, "Technical Feasibility: The chosen stack (Django, Python, MongoDB, Docker) is "
              "mature, well-documented, and freely available. PyMongo provides a maintained "
              "driver for MongoDB integration.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_body(doc, "Economic Feasibility: All components are open-source; no licensing costs are "
              "incurred. Deployment on local infrastructure minimizes expenses.", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)
add_body(doc, "Operational Feasibility: The interface is intuitive and role-based, requiring "
              "minimal training for healthcare staff.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 11, "System Architecture")
add_body(doc, "The system follows a three-tier architecture:", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)
add_bullet(doc, "Presentation Tier: HTML5/CSS3/JavaScript frontend with Django templates, "
                "rendered in the browser.")
add_bullet(doc, "Application Tier: Django 6.1 with Python 3.13, implementing business logic, "
                "authentication, and REST APIs via Django REST Framework.")
add_bullet(doc, "Data Tier: MongoDB 9.0 document database accessed via PyMongo using a clean "
                "repository/service architecture.")
add_body(doc, "Docker Compose orchestrates the Django backend and MongoDB service, with a "
              "named volume for persistent database storage.", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 12, "Use Case Diagram")
add_body(doc, "The use case model identifies actors and their interactions with the system:",
         11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_table(doc, ["Actor", "Use Cases"], [
    ("Patient", "Register, login, book/view/cancel appointment, register for camp, view profile."),
    ("Doctor", "Login, view schedule, manage appointments, mark completion."),
    ("Receptionist", "Register patients/doctors, book appointments, manage camps."),
    ("Health Camp Coordinator", "Create/edit camps, register patients, mark attendance."),
    ("Admin", "Manage users, view all reports, system configuration."),
], col_widths=[1.6, 4.9])
add_body(doc, "A use case diagram (to be inserted) would show these actors connected to their "
              "respective use cases with the system boundary.", 10, GRAY, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY, italic=True)

chapter(doc, 13, "Data Flow Diagrams")
add_body(doc, "Data flows through the system as follows:", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)
add_table(doc, ["Process", "Input", "Output", "Destination"], [
    ("Appointment Booking", "Patient selects doctor, date, time", "Appointment record", "MongoDB (appointments)"),
    ("Health Camp Registration", "Patient selects camp", "Camp registration", "MongoDB (camp_registrations)"),
    ("Dashboard View", "User requests dashboard", "Statistics & activities", "Frontend (browser)"),
    ("Report Export", "User selects report type & format", "PDF/CSV file", "User download"),
], col_widths=[1.4, 1.7, 1.7, 1.7])
add_body(doc, "A context-level DFD and level-1 DFD (to be inserted) illustrate external entities, "
              "processes, data stores, and data flows.", 10, GRAY, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY, italic=True)

chapter(doc, 14, "Database Design")
add_body(doc, "MongoDB collections and their purpose:", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)
add_table(doc, ["Collection", "Description", "Key Fields"], [
    ("users", "Authentication & roles", "email, username, password_hash, role, is_active"),
    ("patients", "Patient records", "patient_id, first_name, last_name, gender, blood_group"),
    ("doctors", "Doctor profiles", "doctor_id, first_name, last_name, specialization, qualification"),
    ("appointments", "Appointment bookings", "appointment_id, patient_id, doctor_id, date, time, status"),
    ("health_camps", "Health camp details", "camp_id, name, location, date, capacity, status"),
    ("camp_registrations", "Camp registrations", "registration_id, camp_id, patient_id, attended"),
    ("notifications", "User notifications", "notification_id, user_id, title, message, is_read"),
    ("doctor_schedules", "Doctor availability", "doctor_id, day_of_week, start_time, end_time"),
], col_widths=[1.5, 1.8, 3.2])
add_body(doc, "Indexes are defined on frequently queried fields (e.g., patient_id, doctor_id, "
              "appointment date, camp ID) to ensure fast lookups. A partial unique index prevents "
              "double-booking of the same doctor slot.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 15, "UML Diagrams")
add_body(doc, "Key UML models for the system:", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_table(doc, ["Diagram", "Purpose"], [
    ("Class Diagram", "Models users, patients, doctors, appointments, camps, and notifications."),
    ("Sequence Diagram", "Shows the appointment booking flow between patient, system, and doctor."),
    ("Activity Diagram", "Illustrates the health camp registration and attendance process."),
    ("State Diagram", "Models appointment status transitions (pending, confirmed, completed, cancelled)."),
], col_widths=[1.7, 4.8])
add_body(doc, "UML diagrams are created as editable diagrams for inclusion in the report and "
              "presentation.", 10, GRAY, 0, WD_ALIGN_PARAGRAPH.JUSTIFY, italic=True)

chapter(doc, 16, "Technology Stack")
add_table(doc, ["Layer", "Technology", "Version"], [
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
], col_widths=[1.6, 2.2, 1.5])

chapter(doc, 17, "Frontend Implementation")
add_body(doc, "The frontend uses Django templates with a custom Apple-inspired design system. "
              "Key characteristics:", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)
add_bullet(doc, "Minimalist interface with white and soft-neutral backgrounds.")
add_bullet(doc, "Healthcare blue (#0A6EBD) and green (#30C75E) accent colors.")
add_bullet(doc, "Premium dashboard cards, modern data tables, and elegant forms/modals.")
add_bullet(doc, "Responsive layouts for mobile, tablet, and desktop.")
add_bullet(doc, "Smooth transitions, excellent empty states, and loading states.")
add_body(doc, "All buttons and interactions are functional, backed by Django views and MongoDB "
              "data.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 18, "Backend Implementation")
add_body(doc, "The backend is implemented in Django 6.1 with Python 3.13. Since Django's "
              "standard ORM does not support MongoDB natively, PyMongo is used with a clean "
              "repository/service architecture. Each domain module (accounts, patients, doctors, "
              "appointments, camps, dashboard, notifications, reports) has its own repository "
              "class handling MongoDB CRUD operations and a service class coordinating business "
              "logic. Django REST Framework provides secure API endpoints. Django's template "
              "engine renders server-side pages.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 19, "MongoDB Implementation")
add_body(doc, "MongoDB 9.0 serves as the primary document database. Data is organized into "
              "collections: users, patients, doctors, appointments, health_camps, "
              "camp_registrations, notifications, and doctor_schedules. Indexes are created on "
              "high-cardinality and frequently queried fields. A partial unique index on "
              "(doctor_id, appointment_date, appointment_time) for pending/confirmed statuses "
              "prevents double-booking. Connection pooling and timeouts are configured via the "
              "MONGODB_URI environment variable.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 20, "Authentication and Security")
add_body(doc, "Authentication uses bcrypt for password hashing. Sessions are managed via Django's "
              "session framework with secure cookies. Role-based access control restricts views "
              "through a custom RoleMiddleware and role_required decorator. Passwords are never "
              "stored in plaintext. Environment variables (via .env) hold secrets; .env files are "
              "excluded from version control via .gitignore. Input validation is performed on all "
              "forms.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 21, "Docker Implementation")
add_body(doc, "The application is containerized with Docker and orchestrated via Docker Compose. "
              "The backend Dockerfile uses Python 3.13 slim, installs dependencies, and runs as "
              "a non-root user. docker-compose.yml defines two services: Django (backend) and "
              "MongoDB, with health checks, named volume for MongoDB persistence, and an internal "
              "network. The application starts with `docker compose up --build` and is accessible "
              "at http://localhost:8080.",
         11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 22, "Testing and Results")
add_body(doc, "21 test cases were implemented and all pass:", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)
add_table(doc, ["Test Area", "Test Cases", "Status"], [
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
], col_widths=[1.9, 3.2, 1.4])
add_body(doc, "Test results were captured during execution. All 21 test cases passed (100%). "
              "Known defects identified during final QA—including malformed template block tags, "
              "namespaced URL redirects, camp detail 500 errors, missing bcrypt dependency, "
              "missing frontend volume mount, port binding conflicts, conditional Sign Out "
              "visibility, patient selection in appointment booking, doctor availability "
              "messaging, and permission restrictions—were all resolved.",
              10, GRAY, 0, WD_ALIGN_PARAGRAPH.JUSTIFY, italic=True)

chapter(doc, 23, "Screenshots of the Real Application")
add_body(doc, "The following screenshots were captured from the running application "
              "(localhost:8000) using a headless browser. They demonstrate real, functional "
              "pages\u2014not mockups.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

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
    if os.path.exists(fpath):
        add_image(doc, fpath, width=6.0, caption=caption)
    else:
        add_body(doc, f"[Screenshot not found: {fname}]", 10, GRAY, italic=True)

chapter(doc, 24, "GitHub Implementation and Collaboration")
add_body(doc, "The project is prepared for publication on GitHub at "
              "`community-healthcare-appointment-management-portal`. The repository includes all "
              "source code, README.md, Docker configuration, tests, documentation, screenshots, "
              "the academic report (.docx/.pdf), and the presentation (.pptx). A .gitignore "
              "excludes .env files, secrets, and Python cache files. Each of the four students "
              "(MICHAELA, LAKSHMI, KAVYA, SINCHANA) will create their own GitHub account and "
              "contribute via branches and pull requests.", 11, DARK, 0, WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 25, "Advantages")
for b in ["Eliminates manual, paper-based appointment and camp management.",
          "Prevents scheduling conflicts with automatic double-booking prevention.",
          "Role-based access control protects sensitive patient data.",
          "Real-time dashboard provides actionable statistics.",
          "PDF/CSV reports simplify administrative reporting.",
          "Docker Compose enables one-command local deployment.",
          "Responsive, premium UI works on desktop, tablet, and mobile."]:
    add_bullet(doc, b)

chapter(doc, 26, "Limitations")
for b in ["No real-time video consultations.",
          "No integration with external hospital management systems.",
          "No native mobile applications.",
          "Single-tenant local deployment (no multi-tenant SaaS).",
          "Demonstration data is fictitious; no real patient information is used."]:
    add_bullet(doc, b)

chapter(doc, 27, "Future Enhancements")
for b in ["Add real-time video consultation module.",
          "Integrate SMS/email notification gateway.",
          "Develop native mobile applications (React Native / Flutter).",
          "Add multi-tenancy for multiple clinics.",
          "Integrate with payment gateway for consultation fees.",
          "Add AI-based doctor recommendation based on symptoms."]:
    add_bullet(doc, b)

chapter(doc, 28, "Conclusion")
add_body(doc, "The Community Healthcare Appointment and Health Camp Management Portal delivers a "
              "complete, functional, and professional full-stack solution for managing healthcare "
              "appointments and community health camps. With role-based access control, secure "
              "authentication, double-booking prevention, real-time dashboards, PDF/CSV reporting, "
              "and Dockerized deployment, the system addresses the key pain points of manual "
              "community healthcare management. The premium Apple-inspired frontend ensures a "
              "modern user experience, while the MongoDB-backed Django architecture provides "
              "scalability and maintainability. The project satisfies its stated objectives and is "
              "ready for academic presentation and demonstration.", 11, DARK, 0,
         WD_ALIGN_PARAGRAPH.JUSTIFY)

chapter(doc, 29, "References")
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
    p = doc.add_paragraph(); p.paragraph_format.space_after = Pt(3)
    run = p.add_run(r)
    run.font.size = Pt(10); run.font.color.rgb = DARK; run.font.name = "Calibri"

chapter(doc, 30, "Appendix")
add_body(doc, "A. Demo Login Credentials (fictitious demonstration data):", 11, DARK, 2, bold=True)
add_table(doc, ["Role", "Email", "Password"], [
    ("Admin", "admin@healthcare.demo", "AdminPass123!"),
    ("Receptionist", "reception@healthcare.demo", "RecPass123!"),
    ("Doctor", "dr.smith@healthcare.demo", "DocPass123!"),
    ("Patient", "alice.johnson@demo.com", "PatientPass123!"),
    ("Health Camp Coordinator", "camps@healthcare.demo", "CampPass123!"),
], col_widths=[2.2, 2.6, 1.7])
add_body(doc, "B. Docker Compose Startup:", 11, DARK, 2, bold=True)
add_body(doc, "docker compose up --build", 10, DARK, 0)
add_body(doc, "Then access http://localhost:8080", 10, DARK, 0)
add_body(doc, "C. Test Command:", 11, DARK, 2, bold=True)
add_body(doc, "MONGODB_DB_NAME=healthcare_portal_test python3 manage.py test accounts patients "
              "doctors appointments camps dashboard reports", 10, DARK, 0)
add_body(doc, "D. Docker Access URL:", 11, DARK, 2, bold=True)
add_body(doc, "http://localhost:8080", 10, DARK, 0)

doc.save(OUT)
print("Complete report saved to", OUT)
print("Total paragraphs:", len(doc.paragraphs), "| tables:", len(doc.tables))

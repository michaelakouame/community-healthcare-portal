"""
Seed script for fictitious demonstration data.

Run with: python manage.py shell < scripts/seed_data.py
  or:   python scripts/seed_data.py (with DJANGO_SETTINGS_MODULE set)

Never uses real patient information. All records are fictitious.
"""

import os
import django
from datetime import datetime, timedelta

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "healthcare_portal.settings")
django.setup()

from accounts.repository import UserRepository
from patients.repository import PatientRepository
from doctors.repository import DoctorRepository, DoctorScheduleRepository
from appointments.repository import AppointmentRepository
from camps.repository import HealthCampRepository, CampRegistrationRepository
from notifications.repository import NotificationRepository
from core.database import get_database

db = get_database()

# Clear existing data and indexes (demo only)
for coll in ["users", "patients", "doctors", "appointments", "health_camps",
             "camp_registrations", "notifications", "doctor_schedules"]:
    db[coll].delete_many({})
    db[coll].drop_indexes()

# Clear schedule collection too
db["doctor_schedules"].delete_many({})
db["doctor_schedules"].drop_indexes()

user_repo = UserRepository()
patient_repo = PatientRepository()
doctor_repo = DoctorRepository()
schedule_repo = DoctorScheduleRepository()
appointment_repo = AppointmentRepository()
camp_repo = HealthCampRepository()
registration_repo = CampRegistrationRepository()
notification_repo = NotificationRepository()

# ---------------------------------------------------------------- Users
users_data = [
    {"username": "admin1", "email": "admin@healthcare.demo", "password": "AdminPass123!",
     "first_name": "Admin", "last_name": "User", "role": "admin", "phone": "+1-555-0100"},
    {"username": "reception1", "email": "reception@healthcare.demo", "password": "RecPass123!",
     "first_name": "Front", "last_name": "Desk", "role": "receptionist", "phone": "+1-555-0101"},
    {"username": "doctor1", "email": "dr.smith@healthcare.demo", "password": "DocPass123!",
     "first_name": "Sarah", "last_name": "Smith", "role": "doctor", "phone": "+1-555-0102"},
    {"username": "doctor2", "email": "dr.chen@healthcare.demo", "password": "DocPass123!",
     "first_name": "Michael", "last_name": "Chen", "role": "doctor", "phone": "+1-555-0103"},
    {"username": "patient1", "email": "alice.johnson@demo.com", "password": "PatientPass123!",
     "first_name": "Alice", "last_name": "Johnson", "role": "patient", "phone": "+1-555-0201"},
    {"username": "patient2", "email": "bob.williams@demo.com", "password": "PatientPass123!",
     "first_name": "Bob", "last_name": "Williams", "role": "patient", "phone": "+1-555-0202"},
    {"username": "coordinator1", "email": "camps@healthcare.demo", "password": "CampPass123!",
     "first_name": "Elena", "last_name": "Rodriguez", "role": "health_camp_coordinator", "phone": "+1-555-0104"},
]
user_ids = {}
for u in users_data:
    uid = user_repo.create_user(u)
    user_ids[u["username"]] = uid

# ---------------------------------------------------------------- Patients
patients_data = [
    {"user_id": user_ids["patient1"], "first_name": "Alice", "last_name": "Johnson",
     "date_of_birth": "1985-04-12", "gender": "Female", "blood_group": "O+",
     "phone": "+1-555-0201", "email": "alice.johnson@demo.com",
     "address": "123 Maple Street, Springfield",
     "medical_history": "Seasonal allergies. No chronic conditions.",
     "emergency_contact": "Mark Johnson - +1-555-0210"},
    {"user_id": user_ids["patient2"], "first_name": "Bob", "last_name": "Williams",
     "date_of_birth": "1978-09-23", "gender": "Male", "blood_group": "A-",
     "phone": "+1-555-0202", "email": "bob.williams@demo.com",
     "address": "456 Oak Avenue, Springfield",
     "medical_history": "Hypertension (managed).",
     "emergency_contact": "Linda Williams - +1-555-0220"},
    {"user_id": None, "first_name": "Carol", "last_name": "Davis",
     "date_of_birth": "1992-01-15", "gender": "Female", "blood_group": "B+",
     "phone": "+1-555-0203", "email": "carol.davis@demo.com",
     "address": "789 Pine Road, Springfield",
     "medical_history": "None reported.",
     "emergency_contact": "Tom Davis - +1-555-0230"},
    {"user_id": None, "first_name": "David", "last_name": "Wilson",
     "date_of_birth": "1965-11-30", "gender": "Male", "blood_group": "O-",
     "phone": "+1-555-0204", "email": "david.wilson@demo.com",
     "address": "321 Cedar Lane, Springfield",
     "medical_history": "Type 2 diabetes. Seasonal allergies.",
     "emergency_contact": "Susan Wilson - +1-555-0240"},
    {"user_id": None, "first_name": "Eva", "last_name": "Martinez",
     "date_of_birth": "1980-06-08", "gender": "Female", "blood_group": "AB+",
     "phone": "+1-555-0205", "email": "eva.martinez@demo.com",
     "address": "654 Birch Court, Springfield",
     "medical_history": "Asthma (mild).",
     "emergency_contact": "Luis Martinez - +1-555-0250"},
]
patient_ids = []
for p in patients_data:
    pid = patient_repo.create_patient(p)
    patient_ids.append(pid)

# ---------------------------------------------------------------- Doctors
doctors_data = [
    {"user_id": user_ids["doctor1"], "first_name": "Sarah", "last_name": "Smith",
     "specialization": "Cardiology", "qualification": "MD, FACC",
     "experience_years": 12, "phone": "+1-555-0102", "email": "dr.smith@healthcare.demo",
     "address": "Heart Center, Springfield", "consultation_fee": 120, "available": True},
    {"username": "doctor2", "email": "dr.chen@healthcare.demo", "password": "DocPass123!",
     "first_name": "Michael", "last_name": "Chen",
     "specialization": "Pediatrics", "qualification": "MD, FAAP",
     "experience_years": 8, "phone": "+1-555-0103", "email": "dr.chen@healthcare.demo",
     "address": "Children's Clinic, Springfield", "consultation_fee": 100, "available": True},
    {"user_id": None, "first_name": "Priya", "last_name": "Nair",
     "specialization": "Dermatology", "qualification": "MD",
     "experience_years": 6, "phone": "+1-555-0105", "email": "dr.nair@healthcare.demo",
     "address": "Skin Health Clinic, Springfield", "consultation_fee": 90, "available": True},
    {"user_id": None, "first_name": "James", "last_name": "O'Connor",
     "specialization": "Orthopedics", "qualification": "MD, MS Ortho",
     "experience_years": 15, "phone": "+1-555-0106", "email": "dr.oconnor@healthcare.demo",
     "address": "Bone & Joint Center, Springfield", "consultation_fee": 130, "available": True},
]
doctor_ids = []
for d in doctors_data:
    did = doctor_repo.create_doctor(d)
    doctor_ids.append(did)

# Doctor schedules (weekday availability)
schedule_data = [
    (doctor_ids[0], 0, "09:00", "17:00"),
    (doctor_ids[0], 2, "09:00", "17:00"),
    (doctor_ids[0], 4, "09:00", "15:00"),
    (doctor_ids[1], 1, "10:00", "16:00"),
    (doctor_ids[1], 3, "10:00", "16:00"),
    (doctor_ids[2], 0, "11:00", "18:00"),
    (doctor_ids[2], 2, "11:00", "18:00"),
    (doctor_ids[3], 1, "09:00", "14:00"),
    (doctor_ids[3], 4, "09:00", "14:00"),
]
for doc_id, dow, st, et in schedule_data:
    schedule_repo.set_schedule(doc_id, dow, st, et, True)

# ---------------------------------------------------------------- Appointments
appointment_data = [
    {"patient_id": patient_ids[0], "doctor_id": doctor_ids[0],
     "appointment_date": (datetime.utcnow() + timedelta(days=1)).strftime("%Y-%m-%d"),
     "appointment_time": "09:00", "status": "confirmed",
     "reason": "Regular cardiology checkup", "booked_by": user_ids["patient1"]},
    {"patient_id": patient_ids[1], "doctor_id": doctor_ids[1],
     "appointment_date": (datetime.utcnow() + timedelta(days=2)).strftime("%Y-%m-%d"),
     "appointment_time": "10:30", "status": "pending",
     "reason": "Child vaccination consultation", "booked_by": user_ids["patient2"]},
    {"patient_id": patient_ids[2], "doctor_id": doctor_ids[2],
     "appointment_date": (datetime.utcnow() + timedelta(days=3)).strftime("%Y-%m-%d"),
     "appointment_time": "11:00", "status": "pending",
     "reason": "Skin rash evaluation", "booked_by": user_ids["reception1"]},
    {"patient_id": patient_ids[3], "doctor_id": doctor_ids[3],
     "appointment_date": (datetime.utcnow() - timedelta(days=2)).strftime("%Y-%m-%d"),
     "appointment_time": "14:00", "status": "completed",
     "reason": "Knee pain follow-up", "booked_by": user_ids["reception1"]},
    {"patient_id": patient_ids[4], "doctor_id": doctor_ids[0],
     "appointment_date": (datetime.utcnow() - timedelta(days=1)).strftime("%Y-%m-%d"),
     "appointment_time": "09:30", "status": "completed",
     "reason": "Blood pressure review", "booked_by": user_ids["patient1"]},
    {"patient_id": patient_ids[0], "doctor_id": doctor_ids[1],
     "appointment_date": (datetime.utcnow() - timedelta(days=5)).strftime("%Y-%m-%d"),
     "appointment_time": "10:00", "status": "cancelled",
     "reason": "General consultation", "booked_by": user_ids["patient1"]},
]
appointment_ids = []
for a in appointment_data:
    aid = appointment_repo.create_appointment(a)
    appointment_ids.append(aid)

# ---------------------------------------------------------------- Health Camps
camps_data = [
    {"name": "Free Diabetes Screening Camp",
     "description": "Free blood sugar testing and consultation for diabetes management.",
     "date": (datetime.utcnow() + timedelta(days=7)).strftime("%Y-%m-%d"),
     "start_time": "09:00", "end_time": "16:00",
     "location": "Community Center, Springfield",
     "capacity": 50, "coordinator_id": user_ids["coordinator1"],
     "doctors": [doctor_ids[0], doctor_ids[2]], "status": "upcoming"},
    {"name": "Heart Health Awareness Camp",
     "description": "ECG screening and cardiologist consultation camp.",
     "date": (datetime.utcnow() + timedelta(days=14)).strftime("%Y-%m-%d"),
     "start_time": "10:00", "end_time": "15:00",
     "location": "Town Hall, Springfield",
     "capacity": 40, "coordinator_id": user_ids["coordinator1"],
     "doctors": [doctor_ids[0]], "status": "upcoming"},
    {"name": "Pediatric Vaccination Drive",
     "description": "Free vaccination camp for children under 12 years.",
     "date": (datetime.utcnow() + timedelta(days=21)).strftime("%Y-%m-%d"),
     "start_time": "09:00", "end_time": "14:00",
     "location": "School Grounds, Springfield",
     "capacity": 60, "coordinator_id": user_ids["coordinator1"],
     "doctors": [doctor_ids[1]], "status": "upcoming"},
    {"name": "General Health Checkup Camp",
     "description": "Comprehensive health screening camp for all age groups.",
     "date": (datetime.utcnow() - timedelta(days=3)).strftime("%Y-%m-%d"),
     "start_time": "09:00", "end_time": "15:00",
     "location": "Community Center, Springfield",
     "capacity": 50, "coordinator_id": user_ids["coordinator1"],
     "doctors": [doctor_ids[2], doctor_ids[3]], "status": "completed"},
]
camp_ids = []
for c in camps_data:
    cid = camp_repo.create_camp(c)
    camp_ids.append(cid)

# Camp registrations
for i, camp_id in enumerate(camp_ids[:3]):
    for j in range(min(3, len(patient_ids))):
        registration_repo.create_registration({
            "camp_id": camp_id, "patient_id": patient_ids[j], "attended": False,
        })
for j in range(4):
    registration_repo.create_registration({
        "camp_id": camp_ids[3], "patient_id": patient_ids[j], "attended": True,
    })
for i, camp_id in enumerate(camp_ids):
    count = registration_repo.count_by_camp(camp_id)
    camp_repo.update_by_id(camp_id, {"registered_count": count})

# ---------------------------------------------------------------- Notifications
notifications_data = [
    (user_ids["patient1"], "Appointment Confirmed",
     "Your appointment with Dr. Sarah Smith has been confirmed for tomorrow at 09:00.", "success"),
    (user_ids["patient2"], "Appointment Reminder",
     "Reminder: Your appointment with Dr. Michael Chen is scheduled for day after tomorrow at 10:30.", "info"),
    (user_ids["patient1"], "Appointment Completed",
     "Your appointment on blood pressure review has been marked as completed.", "success"),
    (user_ids["coordinator1"], "New Camp Registration",
     "Alice Johnson registered for the Free Diabetes Screening Camp.", "info"),
]
for user_id, title, message, ntype in notifications_data:
    notification_repo.create_notification({
        "user_id": user_id, "title": title, "message": message, "type": ntype,
    })

# ---------------------------------------------------------------- Indexes
user_repo.ensure_indexes()
patient_repo.ensure_indexes()
doctor_repo.ensure_indexes()
appointment_repo.ensure_indexes()
camp_repo.ensure_indexes()
registration_repo.ensure_indexes()
notification_repo.ensure_indexes()

print("=== Seed data inserted successfully ===")
print(f"Users: {user_repo.count()}")
print(f"Patients: {patient_repo.count()}")
print(f"Doctors: {doctor_repo.count()}")
print(f"Appointments: {appointment_repo.count()}")
print(f"Health Camps: {camp_repo.count()}")
print(f"Camp Registrations: {registration_repo.count()}")
print(f"Notifications: {notification_repo.count()}")
print("")
print("Demo login credentials (all passwords end with Pass123!):")
print("  admin@healthcare.demo / AdminPass123!")
print("  reception@healthcare.demo / RecPass123!")
print("  dr.smith@healthcare.demo / DocPass123!")
print("  alice.johnson@demo.com / PatientPass123!")
print("  camps@healthcare.demo / CampPass123!")

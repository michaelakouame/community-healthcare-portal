"""
Tests for appointments app - including conflict prevention.
"""
import os
os.environ["MONGODB_DB_NAME"] = "healthcare_portal_test"

from django.test import TestCase, Client
from django.urls import reverse
from appointments.repository import AppointmentRepository
from patients.repository import PatientRepository
from doctors.repository import DoctorRepository
from accounts.repository import UserRepository


class AppointmentTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.appt_repo = AppointmentRepository()
        from core.database import get_database
        get_database()["users"].delete_many({})
        get_database()["patients"].delete_many({})
        get_database()["doctors"].delete_many({})
        get_database()["appointments"].delete_many({})
        self.patient_repo = PatientRepository()
        self.doctor_repo = DoctorRepository()
        self.user_repo = UserRepository()

        # Receptionist
        self.uid = self.user_repo.create_user({
            "username": "rec3", "email": "rec3@demo.com", "password": "Pass123!",
            "first_name": "Rec", "last_name": "Three", "role": "receptionist",
        })
        self.client.post(reverse("accounts_login"), {
            "email": "rec3@demo.com", "password": "Pass123!",
        })

        # Patient and doctor
        self.pid = self.patient_repo.create_patient({
            "first_name": "Bob", "last_name": "Williams", "gender": "Male",
            "blood_group": "A-", "phone": "+1-555-0202", "email": "bob@demo.com",
        })
        self.did = self.doctor_repo.create_doctor({
            "first_name": "Sarah", "last_name": "Smith", "specialization": "Cardiology",
            "qualification": "MD", "experience_years": 10, "phone": "+1-555-0102",
            "email": "dr.s@demo.com", "consultation_fee": 120,
        })

    def test_book_appointment(self):
        from datetime import datetime, timedelta
        date = (datetime.utcnow() + timedelta(days=1)).strftime("%Y-%m-%d")
        resp = self.client.post(reverse("appointments_create"), {
            "patient_id": self.pid,
            "doctor_id": self.did,
            "appointment_date": date,
            "appointment_time": "09:00",
            "reason": "Checkup",
        })
        self.assertEqual(resp.status_code, 302)

    def test_conflict_prevention(self):
        from datetime import datetime, timedelta
        date = (datetime.utcnow() + timedelta(days=1)).strftime("%Y-%m-%d")
        # Book first
        self.client.post(reverse("appointments_create"), {
            "patient_id": self.pid, "doctor_id": self.did,
            "appointment_date": date, "appointment_time": "09:00",
            "reason": "First",
        })
        # Try to book same slot with a different patient
        pid2 = self.patient_repo.create_patient({
            "first_name": "Carol", "last_name": "Davis", "gender": "Female",
            "blood_group": "B+", "phone": "+1-555-0203", "email": "carol@demo.com",
        })
        resp = self.client.post(reverse("appointments_create"), {
            "patient_id": pid2, "doctor_id": self.did,
            "appointment_date": date, "appointment_time": "09:00",
            "reason": "Conflict",
        })
        # Should NOT create a second appointment - conflict prevented
        count = self.appt_repo.count({
            "doctor_id": self.did, "appointment_date": date,
            "appointment_time": "09:00", "status": {"$in": ["pending", "confirmed"]},
        })
        self.assertEqual(count, 1, "Double-booking should be prevented")

    def test_cancel_appointment(self):
        from datetime import datetime, timedelta
        date = (datetime.utcnow() + timedelta(days=1)).strftime("%Y-%m-%d")
        self.client.post(reverse("appointments_create"), {
            "patient_id": self.pid, "doctor_id": self.did,
            "appointment_date": date, "appointment_time": "10:00",
            "reason": "To cancel",
        })
        appt = self.appt_repo.find_many({"doctor_id": self.did, "appointment_date": date})[0]
        resp = self.client.post(reverse("appointments_cancel", args=[appt["id"]]))
        self.assertEqual(resp.status_code, 302)
        updated = self.appt_repo.find_by_id(appt["id"])
        self.assertEqual(updated["status"], "cancelled")

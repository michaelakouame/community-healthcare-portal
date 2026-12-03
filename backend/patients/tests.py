"""
Tests for patients app.
"""
import os
os.environ["MONGODB_DB_NAME"] = "healthcare_portal_test"

from django.test import TestCase, Client
from django.urls import reverse
from patients.repository import PatientRepository
from accounts.repository import UserRepository


class PatientTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.repo = PatientRepository()
        from core.database import get_database
        get_database()["users"].delete_many({})
        get_database()["patients"].delete_many({})
        self.user_repo = UserRepository()
        # Create a receptionist user and log in
        self.uid = self.user_repo.create_user({
            "username": "rec1", "email": "rec@demo.com", "password": "Pass123!",
            "first_name": "Rec", "last_name": "One", "role": "receptionist",
        })
        self.client.post(reverse("accounts_login"), {
            "email": "rec@demo.com", "password": "Pass123!",
        })

    def test_patient_list(self):
        resp = self.client.get(reverse("patients_list"))
        self.assertEqual(resp.status_code, 200)

    def test_register_patient(self):
        resp = self.client.post(reverse("patients_register"), {
            "first_name": "Jane", "last_name": "Doe",
            "date_of_birth": "1990-01-01", "gender": "Female",
            "blood_group": "O+", "phone": "+1-555-0001",
            "email": "jane@demo.com", "address": "1 Main St",
            "medical_history": "None.", "emergency_contact": "John - 555",
        })
        self.assertEqual(resp.status_code, 302)  # redirect to detail
        # Verify in DB
        patients = self.repo.list_patients()
        self.assertTrue(any(p["email"] == "jane@demo.com" for p in patients))

    def test_patient_detail(self):
        pid = self.repo.create_patient({
            "first_name": "Joe", "last_name": "Blogs", "gender": "Male",
            "blood_group": "A+", "phone": "+1-555-0002", "email": "joe@demo.com",
        })
        resp = self.client.get(reverse("patients_detail", args=[pid]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Joe")

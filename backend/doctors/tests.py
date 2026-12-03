"""
Tests for doctors app.
"""
import os
os.environ["MONGODB_DB_NAME"] = "healthcare_portal_test"

from django.test import TestCase, Client
from django.urls import reverse
from doctors.repository import DoctorRepository
from accounts.repository import UserRepository


class DoctorTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.repo = DoctorRepository()
        from core.database import get_database
        get_database()["users"].delete_many({})
        get_database()["doctors"].delete_many({})
        self.uid = self.user_repo_create()
        self.client.post(reverse("accounts_login"), {
            "email": "rec2@demo.com", "password": "Pass123!",
        })

    def user_repo_create(self):
        from accounts.repository import UserRepository
        return UserRepository().create_user({
            "username": "rec2", "email": "rec2@demo.com", "password": "Pass123!",
            "first_name": "Rec", "last_name": "Two", "role": "receptionist",
        })

    def test_doctor_list(self):
        resp = self.client.get(reverse("doctors_list"))
        self.assertEqual(resp.status_code, 200)

    def test_register_doctor(self):
        resp = self.client.post(reverse("doctors_register"), {
            "first_name": "Sarah", "last_name": "Smith",
            "specialization": "Cardiology", "qualification": "MD",
            "experience_years": "10", "phone": "+1-555-0100",
            "email": "dr.s@demo.com", "address": "Clinic",
            "consultation_fee": "120", "available": "on",
        })
        self.assertEqual(resp.status_code, 302)
        doctors = self.repo.list_doctors()
        self.assertTrue(any(d["email"] == "dr.s@demo.com" for d in doctors))

    def test_doctor_detail(self):
        did = self.repo.create_doctor({
            "first_name": "Priya", "last_name": "Nair",
            "specialization": "Dermatology", "qualification": "MD",
            "experience_years": 5, "phone": "+1-555-0101",
            "email": "dr.p@demo.com", "consultation_fee": 90,
        })
        resp = self.client.get(reverse("doctors_detail", args=[did]))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Priya")

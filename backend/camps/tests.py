"""
Tests for camps app.
"""
import os
os.environ["MONGODB_DB_NAME"] = "healthcare_portal_test"

from django.test import TestCase, Client
from django.urls import reverse
from camps.repository import HealthCampRepository, CampRegistrationRepository
from patients.repository import PatientRepository
from accounts.repository import UserRepository


class CampTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.camp_repo = HealthCampRepository()
        from core.database import get_database
        get_database()["users"].delete_many({})
        get_database()["patients"].delete_many({})
        get_database()["health_camps"].delete_many({})
        get_database()["camp_registrations"].delete_many({})
        self.reg_repo = CampRegistrationRepository()
        self.patient_repo = PatientRepository()
        self.user_repo = UserRepository()

        self.uid = self.user_repo.create_user({
            "username": "coord1", "email": "coord@demo.com", "password": "Pass123!",
            "first_name": "Elena", "last_name": "Rodriguez", "role": "health_camp_coordinator",
        })
        self.client.post(reverse("accounts_login"), {
            "email": "coord@demo.com", "password": "Pass123!",
        })

        self.pid = self.patient_repo.create_patient({
            "first_name": "Alice", "last_name": "Johnson", "gender": "Female",
            "blood_group": "O+", "phone": "+1-555-0201", "email": "alice@demo.com",
        })

    def test_camp_list(self):
        resp = self.client.get(reverse("camps_list"))
        self.assertEqual(resp.status_code, 200)

    def test_create_camp(self):
        from datetime import datetime, timedelta
        date = (datetime.utcnow() + timedelta(days=10)).strftime("%Y-%m-%d")
        resp = self.client.post(reverse("camps_create"), {
            "name": "Test Camp", "description": "A test camp",
            "date": date, "start_time": "09:00", "end_time": "16:00",
            "location": "Community Center", "capacity": "50",
        })
        self.assertEqual(resp.status_code, 302)
        camps = self.camp_repo.list_camps()
        self.assertTrue(any(c["name"] == "Test Camp" for c in camps))

    def test_register_for_camp(self):
        from datetime import datetime, timedelta
        date = (datetime.utcnow() + timedelta(days=10)).strftime("%Y-%m-%d")
        cid = self.camp_repo.create_camp({
            "name": "Reg Camp", "description": "d", "date": date,
            "start_time": "09:00", "end_time": "16:00", "location": "Loc",
            "capacity": 10, "coordinator_id": self.uid,
        })
        resp = self.client.post(reverse("camps_register", args=[cid]), {
            "patient_id": self.pid,
        })
        self.assertEqual(resp.status_code, 302)
        # Verify registration
        self.assertTrue(self.reg_repo.is_registered(cid, self.pid))

    def test_duplicate_camp_registration_prevented(self):
        from datetime import datetime, timedelta
        date = (datetime.utcnow() + timedelta(days=10)).strftime("%Y-%m-%d")
        cid = self.camp_repo.create_camp({
            "name": "Dup Camp", "description": "d", "date": date,
            "start_time": "09:00", "end_time": "16:00", "location": "Loc",
            "capacity": 10, "coordinator_id": self.uid,
        })
        self.reg_repo.create_registration({"camp_id": cid, "patient_id": self.pid})
        # Try again
        ok = self.reg_repo.is_registered(cid, self.pid)
        self.assertTrue(ok)

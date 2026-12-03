"""
Tests for dashboard app.
"""
import os
os.environ["MONGODB_DB_NAME"] = "healthcare_portal_test"

from django.test import TestCase, Client
from django.urls import reverse
from accounts.repository import UserRepository


class DashboardTests(TestCase):
    def setUp(self):
        self.client = Client()
        from core.database import get_database
        get_database()["users"].delete_many({})
        self.uid = UserRepository().create_user({
            "username": "dash1", "email": "dash@demo.com", "password": "Pass123!",
            "first_name": "Dash", "last_name": "User", "role": "admin",
        })
        self.client.post(reverse("accounts_login"), {
            "email": "dash@demo.com", "password": "Pass123!",
        })

    def test_home(self):
        resp = self.client.get(reverse("home"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Dashboard")

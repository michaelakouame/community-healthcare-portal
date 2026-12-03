"""
Tests for accounts app.
"""
from django.test import TestCase, Client
from django.urls import reverse
import os

# Use a test database to avoid polluting the seed data
os.environ["MONGODB_DB_NAME"] = "healthcare_portal_test"


class AccountTests(TestCase):
    def setUp(self):
        self.client = Client()

        from core.database import get_database
        get_database()["users"].delete_many({})
        
    def test_register_page(self):
        resp = self.client.get(reverse("accounts_register"))
        self.assertEqual(resp.status_code, 200)
        self.assertContains(resp, "Create Account")

    def test_login_page(self):
        resp = self.client.get(reverse("accounts_login"))
        self.assertEqual(resp.status_code, 200)

    def test_register_and_login_patient(self):
        # Register
        resp = self.client.post(reverse("accounts_register"), {
            "username": "testpatient",
            "email": "testpatient@demo.com",
            "password1": "TestPass123!",
            "password2": "TestPass123!",
            "first_name": "Test",
            "last_name": "Patient",
            "role": "patient",
            "phone": "+1-555-0000",
        })
        self.assertEqual(resp.status_code, 302)  # redirect to login

        # Login
        resp = self.client.post(reverse("accounts_login"), {
            "email": "testpatient@demo.com",
            "password": "TestPass123!",
        })
        self.assertEqual(resp.status_code, 302)  # redirect to dashboard

        # Access dashboard
        resp = self.client.get(reverse("home"))
        self.assertEqual(resp.status_code, 200)

    def test_login_invalid_credentials(self):
        resp = self.client.post(reverse("accounts_login"), {
            "email": "none@demo.com",
            "password": "wrong",
        })
        self.assertEqual(resp.status_code, 200)  # stays on login with error

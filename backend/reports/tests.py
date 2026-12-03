"""
Tests for reports app.
"""
import os
os.environ["MONGODB_DB_NAME"] = "healthcare_portal_test"

from django.test import TestCase, Client
from django.urls import reverse
from accounts.repository import UserRepository


class ReportsTests(TestCase):
    def setUp(self):
        self.client = Client()
        from core.database import get_database
        get_database()["users"].delete_many({})
        self.uid = UserRepository().create_user({
            "username": "rep1", "email": "rep@demo.com", "password": "Pass123!",
            "first_name": "Rep", "last_name": "User", "role": "admin",
        })
        self.client.post(reverse("accounts_login"), {
            "email": "rep@demo.com", "password": "Pass123!",
        })

    def test_report_list(self):
        resp = self.client.get(reverse("reports_list"))
        self.assertEqual(resp.status_code, 200)

    def test_export_csv(self):
        resp = self.client.get(reverse("reports_export", args=["patients"]) + "?format=csv")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp["Content-Type"], "text/csv")

    def test_export_pdf(self):
        resp = self.client.get(reverse("reports_export", args=["patients"]) + "?format=pdf")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp["Content-Type"], "application/pdf")

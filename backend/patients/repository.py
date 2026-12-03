"""
Patient repository backed by MongoDB.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, List
from datetime import datetime

from core.repository import BaseRepository


class PatientRepository(BaseRepository):
    """Repository for patient records."""

    collection_name = "patients"
    indexes = [
        {"keys": [("patient_id", 1)], "options": {"unique": True}},
        {"keys": [("user_id", 1)]},
        {"keys": [("email", 1)]},
        {"keys": [("created_at", -1)]},
    ]

    def generate_patient_id(self) -> str:
        count = self.count() + 1
        return f"P{count:05d}"

    def find_by_user_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        return self.find_one({"user_id": user_id})

    def find_by_patient_id(self, patient_id: str) -> Optional[Dict[str, Any]]:
        return self.find_one({"patient_id": patient_id})

    def create_patient(self, patient_data: Dict[str, Any]) -> str:
        patient_data["patient_id"] = patient_data.get("patient_id") or self.generate_patient_id()
        patient_data.setdefault("medical_history", "")
        patient_data.setdefault("emergency_contact", "")
        patient_data.setdefault("blood_group", "")
        patient_data.setdefault("gender", "")
        patient_data["created_at"] = datetime.utcnow()
        patient_data["updated_at"] = datetime.utcnow()
        return self.insert_one(patient_data)

    def list_patients(self, skip: int = 0, limit: int = 50, search: str = "") -> List[Dict[str, Any]]:
        filter = {}
        if search:
            filter = {
                "$or": [
                    {"first_name": {"$regex": search, "$options": "i"}},
                    {"last_name": {"$regex": search, "$options": "i"}},
                    {"patient_id": {"$regex": search, "$options": "i"}},
                    {"email": {"$regex": search, "$options": "i"}},
                ]
            }
        return self.find_many(filter, sort=[("created_at", -1)], skip=skip, limit=limit)

    def count_patients(self, search: str = "") -> int:
        filter = {}
        if search:
            filter = {
                "$or": [
                    {"first_name": {"$regex": search, "$options": "i"}},
                    {"last_name": {"$regex": search, "$options": "i"}},
                    {"patient_id": {"$regex": search, "$options": "i"}},
                    {"email": {"$regex": search, "$options": "i"}},
                ]
            }
        return self.count(filter)

    def get_appointment_history(self, patient_id: str, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        from appointments.repository import AppointmentRepository
        return AppointmentRepository().find_many(
            {"patient_id": patient_id}, sort=[("appointment_date", -1), ("appointment_time", -1)],
            skip=skip, limit=limit,
        )

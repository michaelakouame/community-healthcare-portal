"""
Appointment repository backed by MongoDB.
Includes conflict prevention for double-booking.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, List
from datetime import datetime

from core.repository import BaseRepository


class AppointmentRepository(BaseRepository):
    """Repository for appointments."""

    collection_name = "appointments"
    indexes = [
        {"keys": [("appointment_id", 1)], "options": {"unique": True}},
        {"keys": [("patient_id", 1)]},
        {"keys": [("doctor_id", 1)]},
        {"keys": [("status", 1)]},
        {"keys": [("appointment_date", 1)]},
        # Conflict prevention index: one active appointment per doctor per date+time
        {
            "keys": [("doctor_id", 1), ("appointment_date", 1), ("appointment_time", 1)],
            "options": {"unique": True, "partialFilterExpression": {"status": {"$in": ["pending", "confirmed"]}}},
        },
    ]

    def generate_appointment_id(self) -> str:
        count = self.count() + 1
        return f"A{count:05d}"

    def find_by_appointment_id(self, appointment_id: str) -> Optional[Dict[str, Any]]:
        return self.find_one({"appointment_id": appointment_id})

    def create_appointment(self, appointment_data: Dict[str, Any]) -> str:
        appointment_data["appointment_id"] = appointment_data.get("appointment_id") or self.generate_appointment_id()
        appointment_data.setdefault("status", "pending")
        appointment_data.setdefault("reason", "")
        appointment_data.setdefault("notes", "")
        appointment_data["created_at"] = datetime.utcnow()
        appointment_data["updated_at"] = datetime.utcnow()
        return self.insert_one(appointment_data)

    def check_conflict(self, doctor_id: str, date_str: str, time_str: str, exclude_id: str = None) -> bool:
        """Check whether a doctor already has a pending/confirmed appointment at this date+time."""
        filter = {
            "doctor_id": doctor_id,
            "appointment_date": date_str,
            "appointment_time": time_str,
            "status": {"$in": ["pending", "confirmed"]},
        }
        if exclude_id:
            from bson import ObjectId
            try:
                filter["_id"] = {"$ne": ObjectId(exclude_id)}
            except Exception:
                pass
        return self.count(filter) > 0

    def list_appointments(self, skip: int = 0, limit: int = 50, filter: Optional[Dict[str, Any]] = None,
                          search: str = "") -> List[Dict[str, Any]]:
        q = filter or {}
        if search:
            q = {
                "$and": [q] if q else [],
                "$or": [
                    {"appointment_id": {"$regex": search, "$options": "i"}},
                    {"reason": {"$regex": search, "$options": "i"}},
                ],
            }
        return self.find_many(q, sort=[("appointment_date", -1), ("appointment_time", -1)], skip=skip, limit=limit)

    def count_appointments(self, filter: Optional[Dict[str, Any]] = None, search: str = "") -> int:
        q = filter or {}
        if search:
            q = {
                "$and": [q] if q else [],
                "$or": [
                    {"appointment_id": {"$regex": search, "$options": "i"}},
                    {"reason": {"$regex": search, "$options": "i"}},
                ],
            }
        return self.count(q)

    def update_status(self, appointment_id: str, status: str) -> bool:
        from bson import ObjectId
        try:
            oid = ObjectId(appointment_id)
        except Exception:
            return False
        result = self.collection.update_one(
            {"_id": oid}, {"$set": {"status": status, "updated_at": datetime.utcnow()}}
        )
        return result.matched_count > 0

    def get_by_patient(self, patient_id: str, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        return self.find_many(
            {"patient_id": patient_id}, sort=[("appointment_date", -1), ("appointment_time", -1)],
            skip=skip, limit=limit,
        )

    def get_by_doctor(self, doctor_id: str, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        return self.find_many(
            {"doctor_id": doctor_id}, sort=[("appointment_date", -1), ("appointment_time", -1)],
            skip=skip, limit=limit,
        )

    def stats(self) -> Dict[str, int]:
        pipeline = [
            {"$group": {"_id": "$status", "count": {"$sum": 1}}}
        ]
        result = {"pending": 0, "confirmed": 0, "completed": 0, "cancelled": 0, "total": 0}
        for doc in self.aggregate(pipeline):
            result[doc["_id"]] = doc["count"]
            result["total"] += doc["count"]
        return result

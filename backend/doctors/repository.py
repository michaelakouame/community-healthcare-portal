"""
Doctor repository backed by MongoDB.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, List
from datetime import datetime

from core.repository import BaseRepository


class DoctorRepository(BaseRepository):
    """Repository for doctor records."""

    collection_name = "doctors"
    indexes = [
        {"keys": [("doctor_id", 1)], "options": {"unique": True}},
        {"keys": [("user_id", 1)]},
        {"keys": [("specialization", 1)]},
        {"keys": [("email", 1)]},
    ]

    def generate_doctor_id(self) -> str:
        count = self.count() + 1
        return f"D{count:05d}"

    def find_by_doctor_id(self, doctor_id: str) -> Optional[Dict[str, Any]]:
        return self.find_one({"doctor_id": doctor_id})

    def find_by_user_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        return self.find_one({"user_id": user_id})

    def create_doctor(self, doctor_data: Dict[str, Any]) -> str:
        doctor_data["doctor_id"] = doctor_data.get("doctor_id") or self.generate_doctor_id()
        doctor_data.setdefault("qualification", "")
        doctor_data.setdefault("experience_years", 0)
        doctor_data.setdefault("consultation_fee", 0)
        doctor_data.setdefault("available", True)
        doctor_data["created_at"] = datetime.utcnow()
        doctor_data["updated_at"] = datetime.utcnow()
        return self.insert_one(doctor_data)

    def list_doctors(self, skip: int = 0, limit: int = 50, search: str = "", specialization: str = "") -> List[Dict[str, Any]]:
        filter = {}
        if specialization:
            filter["specialization"] = specialization
        if search:
            filter.update({
                "$or": [
                    {"first_name": {"$regex": search, "$options": "i"}},
                    {"last_name": {"$regex": search, "$options": "i"}},
                    {"specialization": {"$regex": search, "$options": "i"}},
                    {"doctor_id": {"$regex": search, "$options": "i"}},
                ]
            })
        return self.find_many(filter, sort=[("created_at", -1)], skip=skip, limit=limit)

    def count_doctors(self, search: str = "", specialization: str = "") -> int:
        filter = {}
        if specialization:
            filter["specialization"] = specialization
        if search:
            filter = {
                "$or": [
                    {"first_name": {"$regex": search, "$options": "i"}},
                    {"last_name": {"$regex": search, "$options": "i"}},
                    {"specialization": {"$regex": search, "$options": "i"}},
                    {"doctor_id": {"$regex": search, "$options": "i"}},
                ]
            }
        return self.count(filter)

    def get_specializations(self) -> List[str]:
        return self.collection.distinct("specialization")


class DoctorScheduleRepository(BaseRepository):
    """Repository for doctor availability schedules."""

    collection_name = "doctor_schedules"
    indexes = [
        {"keys": [("doctor_id", 1), ("day_of_week", 1)], "options": {"unique": True}},
    ]

    def set_schedule(self, doctor_id: str, day_of_week: int, start_time: str, end_time: str, is_available: bool = True) -> str:
        existing = self.find_one({"doctor_id": doctor_id, "day_of_week": day_of_week})
        if existing:
            self.update_by_id(existing["id"], {
                "start_time": start_time,
                "end_time": end_time,
                "is_available": is_available,
            })
            return existing["id"]
        return self.insert_one({
            "doctor_id": doctor_id,
            "day_of_week": day_of_week,
            "start_time": start_time,
            "end_time": end_time,
            "is_available": is_available,
            "created_at": datetime.utcnow(),
        })

    def get_schedule(self, doctor_id: str) -> List[Dict[str, Any]]:
        return self.find_many({"doctor_id": doctor_id}, sort=[("day_of_week", 1)])

    def get_available_slots(self, doctor_id: str, date_str: str) -> List[str]:
        """Return list of available time slots (HH:MM) for a doctor on a date."""
        from datetime import datetime, timedelta
        from appointments.repository import AppointmentRepository

        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        day_of_week = date_obj.weekday()  # 0=Monday

        schedule = self.find_one({"doctor_id": doctor_id, "day_of_week": day_of_week, "is_available": True})
        if not schedule:
            return []

        start = datetime.strptime(schedule["start_time"], "%H:%M")
        end = datetime.strptime(schedule["end_time"], "%H:%M")
        slots = []
        current = start
        while current < end:
            slots.append(current.strftime("%H:%M"))
            current += timedelta(minutes=30)

        # Remove already booked slots
        booked = AppointmentRepository().find_many({
            "doctor_id": doctor_id,
            "appointment_date": date_str,
            "status": {"$in": ["pending", "confirmed"]},
        })
        booked_times = {a["appointment_time"] for a in booked}
        return [s for s in slots if s not in booked_times]

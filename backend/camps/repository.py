"""
Health camp repository backed by MongoDB.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, List
from datetime import datetime

from core.repository import BaseRepository


class HealthCampRepository(BaseRepository):
    """Repository for health camps."""

    collection_name = "health_camps"
    indexes = [
        {"keys": [("camp_id", 1)], "options": {"unique": True}},
        {"keys": [("coordinator_id", 1)]},
        {"keys": [("date", 1)]},
        {"keys": [("status", 1)]},
        {"keys": [("location", 1)]},
    ]

    def generate_camp_id(self) -> str:
        count = self.count() + 1
        return f"C{count:05d}"

    def find_by_camp_id(self, camp_id: str) -> Optional[Dict[str, Any]]:
        return self.find_one({"camp_id": camp_id})

    def create_camp(self, camp_data: Dict[str, Any]) -> str:
        camp_data["camp_id"] = camp_data.get("camp_id") or self.generate_camp_id()
        camp_data.setdefault("registered_count", 0)
        camp_data.setdefault("doctors", [])
        camp_data.setdefault("status", "upcoming")
        camp_data["created_at"] = datetime.utcnow()
        camp_data["updated_at"] = datetime.utcnow()
        return self.insert_one(camp_data)

    def list_camps(self, skip: int = 0, limit: int = 50, filter: Optional[Dict[str, Any]] = None,
                   search: str = "") -> List[Dict[str, Any]]:
        q = filter or {}
        if search:
            q = {
                "$and": [q] if q else [],
                "$or": [
                    {"name": {"$regex": search, "$options": "i"}},
                    {"location": {"$regex": search, "$options": "i"}},
                    {"camp_id": {"$regex": search, "$options": "i"}},
                ],
            }
        return self.find_many(q, sort=[("date", -1)], skip=skip, limit=limit)

    def count_camps(self, filter: Optional[Dict[str, Any]] = None, search: str = "") -> int:
        q = filter or {}
        if search:
            q = {
                "$and": [q] if q else [],
                "$or": [
                    {"name": {"$regex": search, "$options": "i"}},
                    {"location": {"$regex": search, "$options": "i"}},
                    {"camp_id": {"$regex": search, "$options": "i"}},
                ],
            }
        return self.count(q)

    def update_status(self, camp_id: str, status: str) -> bool:
        from bson import ObjectId
        try:
            oid = ObjectId(camp_id)
        except Exception:
            return False
        result = self.collection.update_one(
            {"_id": oid}, {"$set": {"status": status, "updated_at": datetime.utcnow()}}
        )
        return result.matched_count > 0


class CampRegistrationRepository(BaseRepository):
    """Repository for camp registrations."""

    collection_name = "camp_registrations"
    indexes = [
        {"keys": [("registration_id", 1)], "options": {"unique": True}},
        {"keys": [("camp_id", 1)]},
        {"keys": [("patient_id", 1)]},
        # Prevent duplicate registration for same patient in same camp
        {"keys": [("camp_id", 1), ("patient_id", 1)], "options": {"unique": True}},
    ]

    def generate_registration_id(self) -> str:
        count = self.count() + 1
        return f"R{count:05d}"

    def create_registration(self, reg_data: Dict[str, Any]) -> str:
        reg_data["registration_id"] = reg_data.get("registration_id") or self.generate_registration_id()
        reg_data.setdefault("attended", False)
        reg_data["created_at"] = datetime.utcnow()
        return self.insert_one(reg_data)

    def is_registered(self, camp_id: str, patient_id: str) -> bool:
        return self.find_one({"camp_id": camp_id, "patient_id": patient_id}) is not None

    def list_by_camp(self, camp_id: str, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        return self.find_many({"camp_id": camp_id}, sort=[("created_at", -1)], skip=skip, limit=limit)

    def count_by_camp(self, camp_id: str) -> int:
        return self.count({"camp_id": camp_id})

    def list_by_patient(self, patient_id: str, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        return self.find_many({"patient_id": patient_id}, sort=[("created_at", -1)], skip=skip, limit=limit)

    def mark_attendance(self, registration_id: str, attended: bool = True) -> bool:
        return self.update_by_id(registration_id, {"attended": attended})

"""
Health camp service layer.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, Tuple, List

from camps.repository import HealthCampRepository, CampRegistrationRepository
from patients.services import PatientService
from doctors.services import DoctorService


class CampService:
    """Service for health camp operations."""

    def __init__(self) -> None:
        self.repo = HealthCampRepository()
        self.registration_repo = CampRegistrationRepository()

    def create_camp(self, data: Dict[str, Any]) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        try:
            cid = self.repo.create_camp(data)
            camp = self.repo.find_by_id(cid)
            return True, "Health camp created successfully", camp
        except Exception as exc:
            return False, str(exc), None

    def get_camp(self, camp_id: str) -> Optional[Dict[str, Any]]:
        return self.repo.find_by_id(camp_id)

    def update_camp(self, camp_id: str, data: Dict[str, Any]) -> Tuple[bool, str]:
        ok = self.repo.update_by_id(camp_id, data)
        return ok, "Camp updated" if ok else "Camp not found"

    def delete_camp(self, camp_id: str) -> bool:
        return self.repo.delete_by_id(camp_id)

    def list_camps(self, skip: int = 0, limit: int = 50, filter: Optional[Dict[str, Any]] = None,
                   search: str = ""):
        camps = self.repo.list_camps(skip=skip, limit=limit, filter=filter, search=search)
        total = self.repo.count_camps(filter=filter, search=search)
        return camps, total

    def register_for_camp(self, camp_id: str, patient_id: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        if self.registration_repo.is_registered(camp_id, patient_id):
            return False, "Patient already registered for this camp", None
        camp = self.repo.find_by_id(camp_id)
        if not camp:
            return False, "Camp not found", None
        if camp.get("registered_count", 0) >= camp.get("capacity", 0):
            return False, "Camp is at full capacity", None
        try:
            rid = self.registration_repo.create_registration({
                "camp_id": camp_id,
                "patient_id": patient_id,
            })
            # increment registered count
            self.repo.update_by_id(camp_id, {"registered_count": camp.get("registered_count", 0) + 1})
            reg = self.registration_repo.find_by_id(rid)
            return True, "Registered for health camp successfully", reg
        except Exception as exc:
            return False, str(exc), None

    def get_registrations(self, camp_id: str, skip: int = 0, limit: int = 50):
        return self.registration_repo.list_by_camp(camp_id, skip=skip, limit=limit)

    def count_registrations(self, camp_id: str) -> int:
        return self.registration_repo.count_by_camp(camp_id)

    def get_patient_registrations(self, patient_id: str, skip: int = 0, limit: int = 50):
        return self.registration_repo.list_by_patient(patient_id, skip=skip, limit=limit)

    def mark_attendance(self, registration_id: str, attended: bool = True) -> bool:
        return self.registration_repo.mark_attendance(registration_id, attended)

    def stats(self) -> Dict[str, int]:
        total_camps = self.repo.count()
        upcoming = self.repo.count({"status": "upcoming"})
        completed = self.repo.count({"status": "completed"})
        cancelled = self.repo.count({"status": "cancelled"})
        total_registrations = self.registration_repo.count()
        return {
            "total_camps": total_camps,
            "upcoming": upcoming,
            "completed": completed,
            "cancelled": cancelled,
            "total_registrations": total_registrations,
        }


class DoctorServicePlaceholder:
    """Placeholder import convenience for camps views."""
    pass

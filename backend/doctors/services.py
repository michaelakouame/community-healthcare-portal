"""
Doctor service layer.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, Tuple, List

from doctors.repository import DoctorRepository, DoctorScheduleRepository


class DoctorService:
    """Service for doctor operations."""

    def __init__(self) -> None:
        self.repo = DoctorRepository()
        self.schedule_repo = DoctorScheduleRepository()

    def register_doctor(self, data: Dict[str, Any]) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        try:
            did = self.repo.create_doctor(data)
            doctor = self.repo.find_by_id(did)
            return True, "Doctor registered successfully", doctor
        except Exception as exc:
            return False, str(exc), None

    def get_doctor(self, doctor_id: str) -> Optional[Dict[str, Any]]:
        return self.repo.find_by_id(doctor_id)

    def get_doctor_by_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        return self.repo.find_by_user_id(user_id)

    def update_doctor(self, doctor_id: str, data: Dict[str, Any]) -> Tuple[bool, str]:
        ok = self.repo.update_by_id(doctor_id, data)
        return ok, "Doctor updated" if ok else "Doctor not found"

    def list_doctors(self, skip: int = 0, limit: int = 50, search: str = "", specialization: str = ""):
        doctors = self.repo.list_doctors(skip=skip, limit=limit, search=search, specialization=specialization)
        total = self.repo.count_doctors(search=search, specialization=specialization)
        return doctors, total

    def delete_doctor(self, doctor_id: str) -> bool:
        return self.repo.delete_by_id(doctor_id)

    def get_specializations(self) -> List[str]:
        return self.repo.get_specializations()

    def set_schedule(self, doctor_id: str, day_of_week: int, start_time: str, end_time: str, is_available: bool = True) -> str:
        return self.schedule_repo.set_schedule(doctor_id, day_of_week, start_time, end_time, is_available)

    def get_schedule(self, doctor_id: str) -> List[Dict[str, Any]]:
        return self.schedule_repo.get_schedule(doctor_id)

    def get_available_slots(self, doctor_id: str, date_str: str) -> List[str]:
        return self.schedule_repo.get_available_slots(doctor_id, date_str)

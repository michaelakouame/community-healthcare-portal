"""
Patient service layer.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, Tuple, List

from patients.repository import PatientRepository


class PatientService:
    """Service for patient operations."""

    def __init__(self) -> None:
        self.repo = PatientRepository()

    def register_patient(self, data: Dict[str, Any]) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        try:
            pid = self.repo.create_patient(data)
            patient = self.repo.find_by_id(pid)
            return True, "Patient registered successfully", patient
        except Exception as exc:
            return False, str(exc), None

    def get_patient(self, patient_id: str) -> Optional[Dict[str, Any]]:
        return self.repo.find_by_id(patient_id)

    def get_patient_by_user(self, user_id: str) -> Optional[Dict[str, Any]]:
        return self.repo.find_by_user_id(user_id)

    def update_patient(self, patient_id: str, data: Dict[str, Any]) -> Tuple[bool, str]:
        ok = self.repo.update_by_id(patient_id, data)
        return ok, "Patient updated" if ok else "Patient not found"

    def list_patients(self, skip: int = 0, limit: int = 50, search: str = "") -> Tuple[List[Dict[str, Any]], int]:
        patients = self.repo.list_patients(skip=skip, limit=limit, search=search)
        total = self.repo.count_patients(search=search)
        return patients, total

    def delete_patient(self, patient_id: str) -> bool:
        return self.repo.delete_by_id(patient_id)

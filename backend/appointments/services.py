"""
Appointment service layer with conflict prevention.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, Tuple, List

from appointments.repository import AppointmentRepository


class AppointmentService:
    """Service for appointment operations."""

    def __init__(self) -> None:
        self.repo = AppointmentRepository()

    def book_appointment(self, data: Dict[str, Any]) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """Book an appointment, preventing double-booking conflicts."""
        doctor_id = data["doctor_id"]
        date_str = data["appointment_date"]
        time_str = data["appointment_time"]

        # Conflict prevention
        if self.repo.check_conflict(doctor_id, date_str, time_str):
            return False, "This time slot is already booked. Please choose another time.", None

        try:
            aid = self.repo.create_appointment(data)
            appointment = self.repo.find_by_id(aid)
            return True, "Appointment booked successfully", appointment
        except Exception as exc:
            # Duplicate key from race condition
            if "duplicate key" in str(exc).lower() or "E11000" in str(exc):
                return False, "This time slot is already booked. Please choose another time.", None
            return False, str(exc), None

    def get_appointment(self, appointment_id: str) -> Optional[Dict[str, Any]]:
        return self.repo.find_by_id(appointment_id)

    def update_appointment(self, appointment_id: str, data: Dict[str, Any]) -> Tuple[bool, str]:
        # If rescheduling, check conflict
        if "appointment_date" in data or "appointment_time" in data:
            current = self.repo.find_by_id(appointment_id)
            if not current:
                return False, "Appointment not found"
            date_str = data.get("appointment_date", current["appointment_date"])
            time_str = data.get("appointment_time", current["appointment_time"])
            doctor_id = current["doctor_id"]
            if self.repo.check_conflict(doctor_id, date_str, time_str, exclude_id=appointment_id):
                return False, "This time slot is already booked.", None
        ok = self.repo.update_by_id(appointment_id, data)
        return ok, "Appointment updated" if ok else "Appointment not found"

    def cancel_appointment(self, appointment_id: str) -> Tuple[bool, str]:
        ok = self.repo.update_status(appointment_id, "cancelled")
        return ok, "Appointment cancelled" if ok else "Appointment not found"

    def complete_appointment(self, appointment_id: str) -> Tuple[bool, str]:
        ok = self.repo.update_status(appointment_id, "completed")
        return ok, "Appointment marked completed" if ok else "Appointment not found"

    def confirm_appointment(self, appointment_id: str) -> Tuple[bool, str]:
        ok = self.repo.update_status(appointment_id, "confirmed")
        return ok, "Appointment confirmed" if ok else "Appointment not found"

    def list_appointments(self, skip: int = 0, limit: int = 50, filter: Optional[Dict[str, Any]] = None,
                          search: str = ""):
        appointments = self.repo.list_appointments(skip=skip, limit=limit, filter=filter, search=search)
        total = self.repo.count_appointments(filter=filter, search=search)
        return appointments, total

    def stats(self) -> Dict[str, int]:
        return self.repo.stats()

    def get_by_patient(self, patient_id: str, skip: int = 0, limit: int = 50):
        return self.repo.get_by_patient(patient_id, skip=skip, limit=limit)

    def get_by_doctor(self, doctor_id: str, skip: int = 0, limit: int = 50):
        return self.repo.get_by_doctor(doctor_id, skip=skip, limit=limit)

"""
Report repository - read-only aggregation for reports.
"""

from __future__ import annotations

from typing import List, Dict, Any

from core.database import get_database


class ReportRepository:
    """Repository for generating reports."""

    def __init__(self) -> None:
        self.db = get_database()

    def patient_report(self) -> List[Dict[str, Any]]:
        return list(self.db["patients"].find().sort("created_at", -1))

    def appointment_report(self) -> List[Dict[str, Any]]:
        return list(self.db["appointments"].find().sort("appointment_date", -1))

    def doctor_report(self) -> List[Dict[str, Any]]:
        return list(self.db["doctors"].find().sort("created_at", -1))

    def camp_report(self) -> List[Dict[str, Any]]:
        return list(self.db["health_camps"].find().sort("date", -1))

    def notification_report(self) -> List[Dict[str, Any]]:
        return list(self.db["notifications"].find().sort("created_at", -1))

"""Dashboard service layer."""

from __future__ import annotations

from typing import Dict, Any, List

from dashboard.repository import DashboardRepository


class DashboardService:
    def __init__(self) -> None:
        self.repo = DashboardRepository()

    def stats(self) -> Dict[str, int]:
        return self.repo.stats()

    def appointment_stats(self) -> Dict[str, int]:
        return self.repo.appointment_stats()

    def recent_activities(self, limit: int = 10) -> List[Dict[str, Any]]:
        return self.repo.recent_activities(limit=limit)

    def appointments_over_time(self, days: int = 7) -> List[Dict[str, Any]]:
        return self.repo.appointments_over_time(days=days)

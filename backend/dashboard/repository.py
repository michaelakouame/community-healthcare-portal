"""Dashboard read-repository aggregating stats across collections."""

from __future__ import annotations

from typing import Dict, Any, List
from datetime import datetime, timedelta

from core.database import get_database


class DashboardRepository:
    """Aggregated dashboard statistics."""

    def __init__(self) -> None:
        self.db = get_database()

    def stats(self) -> Dict[str, int]:
        return {
            "total_patients": self.db["patients"].count_documents({}),
            "total_doctors": self.db["doctors"].count_documents({}),
            "total_appointments": self.db["appointments"].count_documents({}),
            "total_health_camps": self.db["health_camps"].count_documents({}),
            "total_camp_registrations": self.db["camp_registrations"].count_documents({}),
            "total_notifications": self.db["notifications"].count_documents({}),
        }

    def appointment_stats(self) -> Dict[str, int]:
        pipeline = [{"$group": {"_id": "$status", "count": {"$sum": 1}}}]
        result = {"pending": 0, "confirmed": 0, "completed": 0, "cancelled": 0, "total": 0}
        for doc in self.db["appointments"].aggregate(pipeline):
            result[doc["_id"]] = doc["count"]
            result["total"] += doc["count"]
        return result

    def recent_activities(self, limit: int = 10) -> List[Dict[str, Any]]:
        activities = []
        # Recent appointments
        for doc in self.db["appointments"].find().sort("created_at", -1).limit(limit):
            activities.append({
                "type": "appointment",
                "title": "Appointment booked",
                "description": f"Appointment {doc.get('appointment_id')} for patient {doc.get('patient_id')} with doctor {doc.get('doctor_id')}",
                "timestamp": doc.get("created_at"),
            })
        # Recent camps
        for doc in self.db["health_camps"].find().sort("created_at", -1).limit(limit):
            activities.append({
                "type": "camp",
                "title": "Health camp created",
                "description": f"Camp {doc.get('camp_id')}: {doc.get('name')}",
                "timestamp": doc.get("created_at"),
            })
        activities.sort(key=lambda x: x.get("timestamp") or datetime.min, reverse=True)
        return activities[:limit]

    def appointments_over_time(self, days: int = 7) -> List[Dict[str, Any]]:
        from_date = datetime.utcnow() - timedelta(days=days)
        pipeline = [
            {"$match": {"created_at": {"$gte": from_date}}},
            {"$group": {"_id": {"$dateToString": {"format": "%Y-%m-%d", "date": "$created_at"}}, "count": {"$sum": 1}}},
            {"$sort": {"_id": 1}},
        ]
        return list(self.db["appointments"].aggregate(pipeline))

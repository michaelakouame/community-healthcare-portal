"""
Notification repository backed by MongoDB.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, List
from datetime import datetime

from core.repository import BaseRepository


class NotificationRepository(BaseRepository):
    """Repository for notifications."""

    collection_name = "notifications"
    indexes = [
        {"keys": [("notification_id", 1)], "options": {"unique": True}},
        {"keys": [("user_id", 1)]},
        {"keys": [("is_read", 1)]},
        {"keys": [("created_at", -1)]},
    ]

    def generate_notification_id(self) -> str:
        count = self.count() + 1
        return f"N{count:05d}"

    def create_notification(self, data: Dict[str, Any]) -> str:
        data["notification_id"] = data.get("notification_id") or self.generate_notification_id()
        data.setdefault("is_read", False)
        data.setdefault("type", "info")
        data["created_at"] = datetime.utcnow()
        return self.insert_one(data)

    def list_for_user(self, user_id: str, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        return self.find_many({"user_id": user_id}, sort=[("created_at", -1)], skip=skip, limit=limit)

    def count_for_user(self, user_id: str) -> int:
        return self.count({"user_id": user_id})

    def count_unread(self, user_id: str) -> int:
        return self.count({"user_id": user_id, "is_read": False})

    def mark_read(self, notification_id: str) -> bool:
        return self.update_by_id(notification_id, {"is_read": True})

    def mark_all_read(self, user_id: str) -> int:
        result = self.collection.update_many(
            {"user_id": user_id, "is_read": False}, {"$set": {"is_read": True}}
        )
        return result.modified_count

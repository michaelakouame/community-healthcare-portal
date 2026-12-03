"""
Notification service layer.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, Tuple, List

from notifications.repository import NotificationRepository


class NotificationService:
    """Service for notification operations."""

    def __init__(self) -> None:
        self.repo = NotificationRepository()

    def create_notification(self, user_id: str, title: str, message: str,
                            notif_type: str = "info", related_id: str = "") -> str:
        return self.repo.create_notification({
            "user_id": user_id,
            "title": title,
            "message": message,
            "type": notif_type,
            "related_id": related_id,
        })

    def list_for_user(self, user_id: str, skip: int = 0, limit: int = 50):
        return self.repo.list_for_user(user_id, skip=skip, limit=limit)

    def count_for_user(self, user_id: str) -> int:
        return self.repo.count_for_user(user_id)

    def count_unread(self, user_id: str) -> int:
        return self.repo.count_unread(user_id)

    def mark_read(self, notification_id: str) -> bool:
        return self.repo.mark_read(notification_id)

    def mark_all_read(self, user_id: str) -> int:
        return self.repo.mark_all_read(user_id)

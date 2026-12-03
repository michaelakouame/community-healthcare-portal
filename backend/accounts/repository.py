"""
User repository backed by MongoDB.

Handles CRUD for user accounts stored in the ``users`` collection.
Passwords are hashed with bcrypt before storage.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, List
import bcrypt

from core.repository import BaseRepository


class UserRepository(BaseRepository):
    """Repository for user accounts."""

    collection_name = "users"
    indexes = [
        {"keys": [("email", 1)], "options": {"unique": True}},
        {"keys": [("username", 1)], "options": {"unique": True}},
        {"keys": [("role", 1)]},
    ]

    def ensure_indexes(self) -> None:
        super().ensure_indexes()

    def find_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        return self.find_one({"email": email.lower()})

    def find_by_username(self, username: str) -> Optional[Dict[str, Any]]:
        return self.find_one({"username": username.lower()})

    def email_exists(self, email: str) -> bool:
        return self.find_by_email(email) is not None

    def username_exists(self, username: str) -> bool:
        return self.find_by_username(username) is not None

    def create_user(self, user_data: Dict[str, Any]) -> str:
        """Create a new user with a hashed password."""
        if self.email_exists(user_data["email"]):
            raise ValueError("Email already registered")
        if self.username_exists(user_data["username"]):
            raise ValueError("Username already taken")

        password = user_data.pop("password")
        user_data["password_hash"] = bcrypt.hashpw(
            password.encode("utf-8"), bcrypt.gensalt()
        ).decode("utf-8")
        user_data["email"] = user_data["email"].lower()
        user_data["username"] = user_data["username"].lower()
        user_data["is_active"] = True
        user_data["is_staff"] = user_data.get("role") == "admin"
        return self.insert_one(user_data)

    def verify_password(self, plain_password: str, password_hash: str) -> bool:
        try:
            return bcrypt.checkpw(
                plain_password.encode("utf-8"), password_hash.encode("utf-8")
            )
        except Exception:
            return False

    def authenticate(self, email: str, password: str) -> Optional[Dict[str, Any]]:
        user = self.find_by_email(email)
        if not user or not user.get("is_active"):
            return None
        if self.verify_password(password, user["password_hash"]):
            # remove sensitive hash before returning
            user.pop("password_hash", None)
            return user
        return None

    def update_by_id(self, doc_id: str, updates: Dict[str, Any]) -> bool:
        if "password" in updates:
            password = updates.pop("password")
            updates["password_hash"] = bcrypt.hashpw(
                password.encode("utf-8"), bcrypt.gensalt()
            ).decode("utf-8")
        return super().update_by_id(doc_id, updates)

    def list_by_role(self, role: str, skip: int = 0, limit: int = 50) -> List[Dict[str, Any]]:
        return self.find_many({"role": role}, skip=skip, limit=limit)

    def count_by_role(self, role: str) -> int:
        return self.count({"role": role})

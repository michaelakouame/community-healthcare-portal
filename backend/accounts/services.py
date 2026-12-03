"""
Authentication service layer.

Coordinates user registration, login, and session management using the
UserRepository and Django's session framework.
"""

from __future__ import annotations

from typing import Optional, Dict, Any, Tuple

from accounts.repository import UserRepository


class AuthService:
    """Service for authentication operations."""

    def __init__(self) -> None:
        self.repo = UserRepository()

    def register(
        self,
        username: str,
        email: str,
        password: str,
        first_name: str,
        last_name: str,
        role: str,
        phone: str = "",
    ) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """Register a new user. Returns (success, message, user_dict_or_None)."""
        valid_roles = {
            "admin",
            "doctor",
            "receptionist",
            "patient",
            "health_camp_coordinator",
        }
        if role not in valid_roles:
            return False, "Invalid role", None

        try:
            user_id = self.repo.create_user(
                {
                    "username": username,
                    "email": email,
                    "password": password,
                    "first_name": first_name,
                    "last_name": last_name,
                    "role": role,
                    "phone": phone,
                }
            )
            user = self.repo.find_by_id(user_id)
            return True, "Registration successful", user
        except ValueError as exc:
            return False, str(exc), None

    def login(self, email: str, password: str) -> Tuple[bool, str, Optional[Dict[str, Any]]]:
        """Authenticate a user. Returns (success, message, user_dict_or_None)."""
        user = self.repo.authenticate(email, password)
        if user:
            return True, "Login successful", user
        return False, "Invalid email or password", None

    def get_user_by_id(self, user_id: str) -> Optional[Dict[str, Any]]:
        return UserRepository().find_by_id(user_id)

    @staticmethod
    def full_name(user: Optional[Dict[str, Any]]) -> str:
        if not user:
            return "Unknown"
        return f"{user.get('first_name', '')} {user.get('last_name', '')}".strip() or user.get("username", "Unknown")

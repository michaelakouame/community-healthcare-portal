"""
RoleMiddleware: attaches the current user and role to every request.

Reads user_id from the session and stores the resolved user dict on
request.user (a plain dict, not the Django auth User).
"""

from __future__ import annotations

from accounts.services import AuthService


class RoleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        user_id = request.session.get("user_id")
        if user_id:
            request.user = AuthService().get_user_by_id(user_id) or {}
            if request.user:
                request.session["user_role"] = request.user.get("role")
                request.session["user_name"] = (
                    f"{request.user.get('first_name', '')} {request.user.get('last_name', '')}".strip()
                    or request.user.get("username", "Unknown")
                )
        else:
            request.user = {}
        return self.get_response(request)

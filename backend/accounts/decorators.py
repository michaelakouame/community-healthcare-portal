"""
Decorators for role-based access control.

Used alongside the RoleMiddleware to restrict views to specific user roles.
"""

from functools import wraps
from django.shortcuts import redirect
from django.contrib import messages
from django.http import HttpRequest


def _current_user(request: HttpRequest):
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    from accounts.services import AuthService
    return AuthService().get_user_by_id(user_id)


def role_required(allowed_roles):
    """Decorator: allow access only if user's role is in allowed_roles."""

    def decorator(view_func):
        @wraps(view_func)
        def wrapped(request, *args, **kwargs):
            user = _current_user(request)
            if not user:
                messages.error(request, "Please log in to continue.")
                return redirect("accounts_login")
            if user.get("role") not in allowed_roles:
                messages.error(request, "You do not have permission to access this page.")
                return redirect("home")
            return view_func(request, *args, **kwargs)
        return wrapped
    return decorator


def unauthenticated_user(view_func):
    """Decorator: redirect to dashboard if user is already authenticated."""

    @wraps(view_func)
    def wrapped(request, *args, **kwargs):
        if request.session.get("user_id"):
            return redirect("home")
        return view_func(request, *args, **kwargs)
    return wrapped

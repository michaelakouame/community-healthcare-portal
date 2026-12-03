"""
Account views: registration, login, logout, profile, admin user management.
"""

from __future__ import annotations

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_protect

from accounts.services import AuthService
from accounts.repository import UserRepository
from accounts.decorators import role_required, unauthenticated_user
from accounts.forms import RegisterForm, LoginForm, ProfileForm


def _get_user_from_session(request: HttpRequest):
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    return AuthService().get_user_by_id(user_id)


@unauthenticated_user
@csrf_protect
@require_http_methods(["GET", "POST"])
def register_view(request: HttpRequest) -> HttpResponse:
    """User registration page."""
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        success, message, user = AuthService().register(
            username=form.cleaned_data["username"],
            email=form.cleaned_data["email"],
            password=form.cleaned_data["password1"],
            first_name=form.cleaned_data["first_name"],
            last_name=form.cleaned_data["last_name"],
            role=form.cleaned_data["role"],
            phone=form.cleaned_data.get("phone", ""),
        )
        if success:
            messages.success(request, message)
            return redirect("accounts_login")
        messages.error(request, message)
    return render(request, "accounts/register.html", {"form": form})


@unauthenticated_user
@csrf_protect
@require_http_methods(["GET", "POST"])
def login_view(request: HttpRequest) -> HttpResponse:
    """User login page."""
    form = LoginForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        success, message, user = AuthService().login(
            email=form.cleaned_data["email"],
            password=form.cleaned_data["password"],
        )
        if success:
            request.session["user_id"] = user["id"]
            request.session["user_role"] = user["role"]
            request.session["user_name"] = AuthService.full_name(user)
            messages.success(request, f"Welcome back, {request.session['user_name']}!")
            next_url = request.POST.get("next") or request.GET.get("next") or "home"
            if not next_url or not next_url.startswith("/") or next_url.startswith("//"):
                next_url = "home"
            return redirect(next_url)
        messages.error(request, message)
    return render(request, "accounts/login.html", {"form": form})


@require_http_methods(["GET", "POST"])
def logout_view(request: HttpRequest) -> HttpResponse:
    """User logout."""
    request.session.flush()
    messages.info(request, "You have been logged out.")
    return redirect("accounts_login")


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def profile_view(request: HttpRequest) -> HttpResponse:
    """Current user profile."""
    user = _get_user_from_session(request)
    if not user:
        return redirect("accounts_login")
    return render(request, "accounts/profile.html", {"user": user})


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET", "POST"])
def profile_edit_view(request: HttpRequest) -> HttpResponse:
    """Edit current user profile."""
    user = _get_user_from_session(request)
    if not user:
        return redirect("accounts_login")
    form = ProfileForm(request.POST or None, initial=user)
    if request.method == "POST" and form.is_valid():
        updates = {
            "first_name": form.cleaned_data["first_name"],
            "last_name": form.cleaned_data["last_name"],
            "phone": form.cleaned_data.get("phone", ""),
        }
        if form.cleaned_data.get("new_password"):
            updates["password"] = form.cleaned_data["new_password"]
        UserRepository().update_by_id(user["id"], updates)
        messages.success(request, "Profile updated successfully.")
        return redirect("accounts_profile")
    return render(request, "accounts/profile_edit.html", {"form": form, "user": user})


@role_required(["admin"])
@require_http_methods(["GET"])
def user_list_view(request: HttpRequest) -> HttpResponse:
    """Admin: list all users."""
    users = UserRepository().find_many(sort=[("created_at", -1)], limit=200)
    return render(request, "accounts/user_list.html", {"users": users})


@role_required(["admin"])
@require_http_methods(["POST"])
def user_delete_view(request: HttpRequest, user_id: str) -> HttpResponse:
    """Admin: delete a user."""
    UserRepository().delete_by_id(user_id)
    messages.success(request, "User deleted.")
    return redirect("accounts_user_list")

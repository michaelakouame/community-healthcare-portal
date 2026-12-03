"""
Notification views.
"""

from __future__ import annotations

from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.views.decorators.http import require_http_methods

from notifications.services import NotificationService
from accounts.decorators import role_required


def _svc() -> NotificationService:
    return NotificationService()


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def notification_list_view(request: HttpRequest) -> HttpResponse:
    user_id = request.session.get("user_id")
    page = int(request.GET.get("page", 1))
    limit = 20
    skip = (page - 1) * limit
    notifications = _svc().list_for_user(user_id, skip=skip, limit=limit)
    total = _svc().count_for_user(user_id)
    unread = _svc().count_unread(user_id)
    total_pages = max(1, (total + limit - 1) // limit)
    return render(request, "notifications/notification_list.html", {
        "notifications": notifications,
        "total": total,
        "unread": unread,
        "page": page,
        "total_pages": total_pages,
    })


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["POST"])
def notification_mark_read_view(request: HttpRequest, notification_id: str) -> HttpResponse:
    _svc().mark_read(notification_id)
    return redirect("notifications_list")


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["POST"])
def notification_mark_all_read_view(request: HttpRequest) -> HttpResponse:
    user_id = request.session.get("user_id")
    _svc().mark_all_read(user_id)
    messages.success(request, "All notifications marked as read.")
    return redirect("notifications_list")

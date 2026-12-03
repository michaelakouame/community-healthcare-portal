"""
Dashboard views.
"""

from __future__ import annotations

from django.shortcuts import render
from django.http import HttpRequest, HttpResponse
from django.views.decorators.http import require_http_methods
from django.contrib.auth.decorators import login_required

from dashboard.services import DashboardService
from accounts.decorators import role_required


def _svc() -> DashboardService:
    return DashboardService()


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def home_view(request: HttpRequest) -> HttpResponse:
    stats = _svc().stats()
    appointment_stats = _svc().appointment_stats()
    activities = _svc().recent_activities(limit=10)
    over_time = _svc().appointments_over_time(days=7)
    return render(request, "dashboard/home.html", {
        "stats": stats,
        "appointment_stats": appointment_stats,
        "activities": activities,
        "over_time": over_time,
    })

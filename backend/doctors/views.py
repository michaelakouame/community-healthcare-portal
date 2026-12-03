"""
Doctor views.
"""

from __future__ import annotations

from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.views.decorators.http import require_http_methods

from doctors.services import DoctorService
from accounts.decorators import role_required


def _svc() -> DoctorService:
    return DoctorService()


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def doctor_list_view(request: HttpRequest) -> HttpResponse:
    search = request.GET.get("search", "")
    specialization = request.GET.get("specialization", "")
    page = int(request.GET.get("page", 1))
    limit = 20
    skip = (page - 1) * limit
    doctors, total = _svc().list_doctors(skip=skip, limit=limit, search=search, specialization=specialization)
    total_pages = max(1, (total + limit - 1) // limit)
    specializations = _svc().get_specializations()
    return render(request, "doctors/doctor_list.html", {
        "doctors": doctors,
        "total": total,
        "page": page,
        "total_pages": total_pages,
        "search": search,
        "specialization": specialization,
        "specializations": specializations,
    })


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def doctor_detail_view(request: HttpRequest, doctor_id: str) -> HttpResponse:
    doctor = _svc().get_doctor(doctor_id)
    if not doctor:
        messages.error(request, "Doctor not found.")
        return redirect("doctors_list")
    schedule = _svc().get_schedule(doctor_id)
    return render(request, "doctors/doctor_detail.html", {
        "doctor": doctor,
        "schedule": schedule,
    })


@role_required(["admin", "receptionist"])
@require_http_methods(["GET", "POST"])
def doctor_register_view(request: HttpRequest) -> HttpResponse:
    specializations = _svc().get_specializations()
    if request.method == "POST":
        data = {
            "first_name": request.POST.get("first_name", "").strip(),
            "last_name": request.POST.get("last_name", "").strip(),
            "specialization": request.POST.get("specialization", "").strip(),
            "qualification": request.POST.get("qualification", "").strip(),
            "experience_years": int(request.POST.get("experience_years") or 0),
            "phone": request.POST.get("phone", "").strip(),
            "email": request.POST.get("email", "").strip().lower(),
            "address": request.POST.get("address", "").strip(),
            "consultation_fee": float(request.POST.get("consultation_fee") or 0),
            "available": request.POST.get("available") == "on",
            "user_id": request.session.get("user_id", ""),
        }
        success, message, doctor = _svc().register_doctor(data)
        if success:
            messages.success(request, message)
            return redirect("doctors_detail", doctor_id=doctor["id"])
        messages.error(request, message)
    return render(request, "doctors/doctor_register.html", {"specializations": specializations})


@role_required(["admin", "receptionist"])
@require_http_methods(["POST"])
def doctor_delete_view(request: HttpRequest, doctor_id: str) -> HttpResponse:
    _svc().delete_doctor(doctor_id)
    messages.success(request, "Doctor deleted.")
    return redirect("doctors_list")


@role_required(["admin", "doctor", "receptionist"])
@require_http_methods(["GET", "POST"])
def doctor_schedule_view(request: HttpRequest, doctor_id: str) -> HttpResponse:
    doctor = _svc().get_doctor(doctor_id)
    if not doctor:
        messages.error(request, "Doctor not found.")
        return redirect("doctors_list")
    schedule = _svc().get_schedule(doctor_id)
    days = [
        ("0", "Monday"), ("1", "Tuesday"), ("2", "Wednesday"),
        ("3", "Thursday"), ("4", "Friday"), ("5", "Saturday"), ("6", "Sunday"),
    ]
    if request.method == "POST":
        day_of_week = int(request.POST.get("day_of_week", 0))
        start_time = request.POST.get("start_time", "")
        end_time = request.POST.get("end_time", "")
        is_available = request.POST.get("is_available") == "on"
        _svc().set_schedule(doctor_id, day_of_week, start_time, end_time, is_available)
        messages.success(request, "Schedule updated.")
        return redirect("doctors_schedule", doctor_id=doctor_id)
    return render(request, "doctors/doctor_schedule.html", {
        "doctor": doctor,
        "schedule": schedule,
        "days": days,
    })

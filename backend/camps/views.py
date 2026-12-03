"""
Health camp views.
"""

from __future__ import annotations

from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.views.decorators.http import require_http_methods

from camps.services import CampService
from patients.services import PatientService
from doctors.services import DoctorService
from accounts.decorators import role_required


def _svc() -> CampService:
    return CampService()


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def camp_list_view(request: HttpRequest) -> HttpResponse:
    search = request.GET.get("search", "")
    status_filter = request.GET.get("status", "")
    page = int(request.GET.get("page", 1))
    limit = 20
    skip = (page - 1) * limit

    filter = {}
    if status_filter:
        filter["status"] = status_filter

    camps, total = _svc().list_camps(skip=skip, limit=limit, filter=filter, search=search)
    total_pages = max(1, (total + limit - 1) // limit)

    return render(request, "camps/camp_list.html", {
        "camps": camps,
        "total": total,
        "page": page,
        "total_pages": total_pages,
        "search": search,
        "status_filter": status_filter,
        "statuses": ["upcoming", "completed", "cancelled"],
    })


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def camp_detail_view(request: HttpRequest, camp_id: str) -> HttpResponse:
    camp = _svc().get_camp(camp_id)
    if not camp:
        messages.error(request, "Health camp not found.")
        return redirect("camps_list")
    registrations = _svc().get_registrations(camp_id, limit=50)
    # enrich registrations with patient info
    patient_svc = PatientService()
    for reg in registrations:
        patient = patient_svc.get_patient(reg["patient_id"])
        reg["patient_name"] = f"{patient.get('first_name', '')} {patient.get('last_name', '')}".strip() if patient else "Unknown"
    return render(request, "camps/camp_detail.html", {
        "camp": camp,
        "registrations": registrations,
    })


@role_required(["admin", "receptionist", "health_camp_coordinator"])
@require_http_methods(["GET", "POST"])
def camp_create_view(request: HttpRequest) -> HttpResponse:
    doctors, _ = DoctorService().list_doctors(limit=200)
    if request.method == "POST":
        data = {
            "name": request.POST.get("name", "").strip(),
            "description": request.POST.get("description", "").strip(),
            "date": request.POST.get("date", "").strip(),
            "start_time": request.POST.get("start_time", "").strip(),
            "end_time": request.POST.get("end_time", "").strip(),
            "location": request.POST.get("location", "").strip(),
            "capacity": int(request.POST.get("capacity") or 50),
            "coordinator_id": request.session.get("user_id", ""),
            "doctors": request.POST.getlist("doctors"),
        }
        success, message, camp = _svc().create_camp(data)
        if success:
            messages.success(request, message)
            return redirect("camps_detail", camp_id=camp["id"])
        messages.error(request, message)
    return render(request, "camps/camp_create.html", {"doctors": doctors})


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["POST"])
def camp_register_view(request: HttpRequest, camp_id: str) -> HttpResponse:
    patient_svc = PatientService()
    user_id = request.session.get("user_id")
    user_role = request.session.get("user_role")

    patient_id = request.POST.get("patient_id", "").strip()
    if user_role == "patient":
        patient = patient_svc.repo.find_by_user_id(user_id)
        if patient:
            patient_id = patient["id"]

    if not patient_id:
        messages.error(request, "Patient selection is required.")
        return redirect("camps_detail", camp_id=camp_id)

    success, message, reg = _svc().register_for_camp(camp_id, patient_id)
    if success:
        messages.success(request, message)
    else:
        messages.error(request, message)
    return redirect("camps_detail", camp_id=camp_id)


@role_required(["admin", "receptionist", "health_camp_coordinator"])
@require_http_methods(["POST"])
def camp_delete_view(request: HttpRequest, camp_id: str) -> HttpResponse:
    _svc().delete_camp(camp_id)
    messages.success(request, "Health camp deleted.")
    return redirect("camps_list")


@role_required(["admin", "receptionist", "health_camp_coordinator"])
@require_http_methods(["POST"])
def camp_mark_attendance_view(request: HttpRequest, registration_id: str) -> HttpResponse:
    attended = request.POST.get("attended") == "on"
    camp_id = request.POST.get("camp_id", "")
    _svc().mark_attendance(registration_id, attended)
    messages.success(request, "Attendance updated.")
    return redirect("camps_detail", camp_id=camp_id)


@role_required(["admin", "receptionist", "health_camp_coordinator"])
@require_http_methods(["GET", "POST"])
def camp_edit_view(request: HttpRequest, camp_id: str) -> HttpResponse:
    camp = _svc().get_camp(camp_id)
    if not camp:
        messages.error(request, "Camp not found.")
        return redirect("camps_list")
    doctors, _ = DoctorService().list_doctors(limit=200)
    if request.method == "POST":
        data = {
            "name": request.POST.get("name", "").strip(),
            "description": request.POST.get("description", "").strip(),
            "date": request.POST.get("date", "").strip(),
            "start_time": request.POST.get("start_time", "").strip(),
            "end_time": request.POST.get("end_time", "").strip(),
            "location": request.POST.get("location", "").strip(),
            "capacity": int(request.POST.get("capacity") or 50),
            "doctors": request.POST.getlist("doctors"),
        }
        success, message = _svc().update_camp(camp_id, data)
        if success:
            messages.success(request, message)
            return redirect("camps_detail", camp_id=camp_id)
        messages.error(request, message)
    return render(request, "camps/camp_edit.html", {"camp": camp, "doctors": doctors})

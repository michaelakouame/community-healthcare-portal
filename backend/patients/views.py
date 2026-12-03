"""
Patient views.
"""

from __future__ import annotations

from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.views.decorators.http import require_http_methods

from patients.services import PatientService
from accounts.decorators import role_required


def _svc() -> PatientService:
    return PatientService()


@role_required(["admin", "doctor", "receptionist", "health_camp_coordinator", "patient"])
@require_http_methods(["GET"])
def patient_list_view(request: HttpRequest) -> HttpResponse:
    search = request.GET.get("search", "")
    page = int(request.GET.get("page", 1))
    limit = 20
    skip = (page - 1) * limit
    patients, total = _svc().list_patients(skip=skip, limit=limit, search=search)
    total_pages = max(1, (total + limit - 1) // limit)
    return render(request, "patients/patient_list.html", {
        "patients": patients,
        "total": total,
        "page": page,
        "total_pages": total_pages,
        "search": search,
    })


@role_required(["admin", "doctor", "receptionist", "health_camp_coordinator", "patient"])
@require_http_methods(["GET"])
def patient_detail_view(request: HttpRequest, patient_id: str) -> HttpResponse:
    patient = _svc().get_patient(patient_id)
    if not patient:
        messages.error(request, "Patient not found.")
        return redirect("patients_list")
    history = _svc().repo.get_appointment_history(patient_id, limit=10)
    return render(request, "patients/patient_detail.html", {
        "patient": patient,
        "appointments": history,
    })


@role_required(["admin", "receptionist"])
@require_http_methods(["GET", "POST"])
def patient_register_view(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        data = {
            "first_name": request.POST.get("first_name", "").strip(),
            "last_name": request.POST.get("last_name", "").strip(),
            "date_of_birth": request.POST.get("date_of_birth", ""),
            "gender": request.POST.get("gender", ""),
            "blood_group": request.POST.get("blood_group", ""),
            "phone": request.POST.get("phone", "").strip(),
            "email": request.POST.get("email", "").strip().lower(),
            "address": request.POST.get("address", "").strip(),
            "medical_history": request.POST.get("medical_history", "").strip(),
            "emergency_contact": request.POST.get("emergency_contact", "").strip(),
            "user_id": request.session.get("user_id", ""),
        }
        success, message, patient = _svc().register_patient(data)
        if success:
            messages.success(request, message)
            return redirect("patients_detail", patient_id=patient["id"])
        messages.error(request, message)
    return render(request, "patients/patient_register.html")


@role_required(["admin", "receptionist"])
@require_http_methods(["POST"])
def patient_delete_view(request: HttpRequest, patient_id: str) -> HttpResponse:
    _svc().delete_patient(patient_id)
    messages.success(request, "Patient deleted.")
    return redirect("patients_list")

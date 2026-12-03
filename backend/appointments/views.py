"""
Appointment views.
"""

from __future__ import annotations

from datetime import date, datetime
from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpRequest, HttpResponse
from django.views.decorators.http import require_http_methods

from appointments.services import AppointmentService
from doctors.services import DoctorService
from patients.services import PatientService
from accounts.decorators import role_required


def _svc() -> AppointmentService:
    return AppointmentService()


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def appointment_list_view(request: HttpRequest) -> HttpResponse:
    status_filter = request.GET.get("status", "")
    search = request.GET.get("search", "")
    page = int(request.GET.get("page", 1))
    limit = 20
    skip = (page - 1) * limit

    filter = {}
    if status_filter:
        filter["status"] = status_filter

    user_role = request.session.get("user_role")
    user_id = request.session.get("user_id")

    # Role-based filtering
    if user_role == "patient":
        patient_svc = PatientService()
        patient = patient_svc.repo.find_by_user_id(user_id)
        if patient:
            filter["patient_id"] = patient["id"]
    elif user_role == "doctor":
        doctor_svc = DoctorService()
        doctor = doctor_svc.repo.find_by_user_id(user_id)
        if doctor:
            filter["doctor_id"] = doctor["id"]

    appointments, total = _svc().list_appointments(skip=skip, limit=limit, filter=filter, search=search)
    total_pages = max(1, (total + limit - 1) // limit)

    return render(request, "appointments/appointment_list.html", {
        "appointments": appointments,
        "total": total,
        "page": page,
        "total_pages": total_pages,
        "status_filter": status_filter,
        "search": search,
        "statuses": ["pending", "confirmed", "completed", "cancelled"],
    })


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def appointment_book_view(request: HttpRequest) -> HttpResponse:
    doctor_svc = DoctorService()
    patient_svc = PatientService()
    doctors, _ = doctor_svc.list_doctors(limit=200)

    user_role = request.session.get("user_role")
    user_id = request.session.get("user_id")

    # Build patient list based on role
    patients = []
    if user_role == "patient":
        # Patient can only book for themselves
        patient = patient_svc.repo.find_by_user_id(user_id)
        if patient:
            patients = [patient]
    else:
        # Admin/Doctor/Receptionist/Coordinator can book for any patient
        patients, _ = patient_svc.list_patients(limit=200)

    return render(request, "appointments/appointment_book.html", {
        "doctors": doctors,
        "patients": patients,
        "today": date.today().isoformat(),
        "user_role": user_role,
        "user_id": user_id,
    })


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["POST"])
def appointment_create_view(request: HttpRequest) -> HttpResponse:
    patient_svc = PatientService()
    doctor_svc = DoctorService()

    user_role = request.session.get("user_role")
    user_id = request.session.get("user_id")

    # Determine patient
    patient_id = request.POST.get("patient_id", "").strip()
    if user_role == "patient":
        patient = patient_svc.repo.find_by_user_id(user_id)
        if patient:
            patient_id = patient["id"]

    doctor_id = request.POST.get("doctor_id", "").strip()
    date_str = request.POST.get("appointment_date", "").strip()
    time_str = request.POST.get("appointment_time", "").strip()
    reason = request.POST.get("reason", "").strip()

    if not patient_id or not doctor_id or not date_str or not time_str:
        messages.error(request, "All fields are required.")
        return redirect("appointments_book")

    # Validate doctor exists
    doctor = doctor_svc.get_doctor(doctor_id)
    if not doctor:
        messages.error(request, "Invalid doctor selected.")
        return redirect("appointments_book")

    # Get patient name for display
    patient = patient_svc.get_patient(patient_id)
    if not patient:
        messages.error(request, "Invalid patient selected.")
        return redirect("appointments_book")

    success, message, appointment = _svc().book_appointment({
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "appointment_date": date_str,
        "appointment_time": time_str,
        "reason": reason,
        "booked_by": user_id,
    })
    if success:
        messages.success(request, message)
        return redirect("appointments_detail", appointment_id=appointment["id"])
    messages.error(request, message)
    return redirect("appointments_book")


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def appointment_detail_view(request: HttpRequest, appointment_id: str) -> HttpResponse:
    appointment = _svc().get_appointment(appointment_id)
    if not appointment:
        messages.error(request, "Appointment not found.")
        return redirect("appointments_list")
    return render(request, "appointments/appointment_detail.html", {"appointment": appointment})


@role_required(["admin", "doctor", "receptionist", "patient"])
@require_http_methods(["POST"])
def appointment_cancel_view(request: HttpRequest, appointment_id: str) -> HttpResponse:
    ok, message = _svc().cancel_appointment(appointment_id)
    if ok:
        messages.success(request, message)
    else:
        messages.error(request, message)
    return redirect("appointments_list")


@role_required(["admin", "doctor", "receptionist"])
@require_http_methods(["POST"])
def appointment_complete_view(request: HttpRequest, appointment_id: str) -> HttpResponse:
    ok, message = _svc().complete_appointment(appointment_id)
    if ok:
        messages.success(request, message)
    else:
        messages.error(request, message)
    return redirect("appointments_list")


@role_required(["admin", "doctor", "receptionist", "patient", "health_camp_coordinator"])
@require_http_methods(["GET"])
def available_slots_view(request: HttpRequest) -> HttpResponse:
    """AJAX-friendly endpoint returning available slots for a doctor on a date."""
    from django.http import JsonResponse
    doctor_id = request.GET.get("doctor_id", "")
    date_str = request.GET.get("date", "")
    if not doctor_id or not date_str:
        return JsonResponse({"slots": [], "has_schedule": False, "message": "Doctor ID and date are required."})
    doctor_svc = DoctorService()
    try:
        from datetime import datetime
        date_obj = datetime.strptime(date_str, "%Y-%m-%d")
        day_of_week = date_obj.weekday()
    except ValueError:
        return JsonResponse({"slots": [], "has_schedule": False, "message": "Invalid date format."})
    all_schedule = doctor_svc.schedule_repo.get_schedule(doctor_id)
    day_schedule = [s for s in all_schedule if s.get("day_of_week") == day_of_week and s.get("is_available")]
    if not day_schedule:
        return JsonResponse({
            "slots": [],
            "has_schedule": False,
            "message": "This doctor has not published availability for this day.",
        })
    slots = doctor_svc.schedule_repo.get_available_slots(doctor_id, date_str)
    return JsonResponse({
        "slots": slots,
        "has_schedule": True,
        "message": "" if slots else "All time slots are already booked for this day.",
    })

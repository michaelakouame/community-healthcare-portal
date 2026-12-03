"""
Report views - PDF and CSV export.
"""

from __future__ import annotations

from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpRequest
from django.views.decorators.http import require_http_methods
from django.contrib import messages

from reports.services import ReportService
from accounts.decorators import role_required


def _svc() -> ReportService:
    return ReportService()


REPORT_CONFIG = {
    "patients": {
        "title": "Patient Report",
        "columns": ["patient_id", "first_name", "last_name", "gender", "blood_group", "phone", "email", "created_at"],
        "data_method": "patient_report_data",
    },
    "appointments": {
        "title": "Appointment Report",
        "columns": ["appointment_id", "patient_id", "doctor_id", "appointment_date", "appointment_time", "status", "reason", "created_at"],
        "data_method": "appointment_report_data",
    },
    "doctors": {
        "title": "Doctor Report",
        "columns": ["doctor_id", "first_name", "last_name", "specialization", "qualification", "phone", "email", "created_at"],
        "data_method": "doctor_report_data",
    },
    "camps": {
        "title": "Health Camp Report",
        "columns": ["camp_id", "name", "location", "date", "start_time", "end_time", "capacity", "status", "created_at"],
        "data_method": "camp_report_data",
    },
    "notifications": {
        "title": "Notification Report",
        "columns": ["notification_id", "user_id", "title", "type", "is_read", "created_at"],
        "data_method": "notification_report_data",
    },
}


@role_required(["admin", "doctor", "receptionist", "health_camp_coordinator"])
@require_http_methods(["GET"])
def report_list_view(request: HttpRequest) -> HttpResponse:
    return render(request, "reports/report_list.html", {"report_types": REPORT_CONFIG})


@role_required(["admin", "doctor", "receptionist", "health_camp_coordinator"])
@require_http_methods(["GET"])
def report_export_view(request: HttpRequest, report_type: str) -> HttpResponse:
    fmt = request.GET.get("format", "csv")
    config = REPORT_CONFIG.get(report_type)
    if not config:
        messages.error(request, "Invalid report type.")
        return redirect("reports_list")

    svc = _svc()
    data = getattr(svc, config["data_method"])()
    columns = config["columns"]

    if fmt == "pdf":
        pdf_bytes = svc.generate_pdf(config["title"], data, columns)
        response = HttpResponse(pdf_bytes, content_type="application/pdf")
        response["Content-Disposition"] = f'attachment; filename="{report_type}_report.pdf"'
        return response
    else:
        csv_content = svc.generate_csv(data, columns)
        response = HttpResponse(csv_content, content_type="text/csv")
        response["Content-Disposition"] = f'attachment; filename="{report_type}_report.csv"'
        return response

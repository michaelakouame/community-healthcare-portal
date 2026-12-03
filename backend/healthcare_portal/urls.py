"""healthcare_portal URL Configuration"""
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

# Import page views from each app
from accounts import views as accounts_views
from patients import views as patients_views
from doctors import views as doctors_views
from appointments import views as appointments_views
from camps import views as camps_views
from dashboard import views as dashboard_views
from notifications import views as notifications_views
from reports import views as reports_views

urlpatterns = [
    # API URLs
    path("api/", include("accounts.urls")),
    path("api/", include("patients.urls")),
    path("api/", include("doctors.urls")),
    path("api/", include("appointments.urls")),
    path("api/", include("camps.urls")),
    path("api/", include("dashboard.urls")),
    path("api/", include("notifications.urls")),
    path("api/", include("reports.urls")),
    # Frontend page routes
    path("", dashboard_views.home_view, name="home"),
    # Accounts pages
    path("accounts/register/", accounts_views.register_view, name="accounts_register"),
    path("accounts/login/", accounts_views.login_view, name="accounts_login"),
    path("accounts/logout/", accounts_views.logout_view, name="accounts_logout"),
    path("accounts/profile/", accounts_views.profile_view, name="accounts_profile"),
    path("accounts/profile/edit/", accounts_views.profile_edit_view, name="accounts_profile_edit"),
    path("accounts/users/", accounts_views.user_list_view, name="accounts_user_list"),
    path("accounts/users/<str:user_id>/delete/", accounts_views.user_delete_view, name="accounts_user_delete"),
    # Patients pages
    path("patients/", patients_views.patient_list_view, name="patients_list"),
    path("patients/register/", patients_views.patient_register_view, name="patients_register"),
    path("patients/<str:patient_id>/", patients_views.patient_detail_view, name="patients_detail"),
    path("patients/<str:patient_id>/delete/", patients_views.patient_delete_view, name="patients_delete"),
    # Doctors pages
    path("doctors/", doctors_views.doctor_list_view, name="doctors_list"),
    path("doctors/register/", doctors_views.doctor_register_view, name="doctors_register"),
    path("doctors/<str:doctor_id>/", doctors_views.doctor_detail_view, name="doctors_detail"),
    path("doctors/<str:doctor_id>/schedule/", doctors_views.doctor_schedule_view, name="doctors_schedule"),
    path("doctors/<str:doctor_id>/delete/", doctors_views.doctor_delete_view, name="doctors_delete"),
    # Appointments pages
    path("appointments/", appointments_views.appointment_list_view, name="appointments_list"),
    path("appointments/book/", appointments_views.appointment_book_view, name="appointments_book"),
    path("appointments/create/", appointments_views.appointment_create_view, name="appointments_create"),
    path("appointments/<str:appointment_id>/", appointments_views.appointment_detail_view, name="appointments_detail"),
    path("appointments/<str:appointment_id>/cancel/", appointments_views.appointment_cancel_view, name="appointments_cancel"),
    path("appointments/<str:appointment_id>/complete/", appointments_views.appointment_complete_view, name="appointments_complete"),
    path("appointments/available-slots/", appointments_views.available_slots_view, name="appointments_available_slots"),
    # Camps pages
    path("camps/", camps_views.camp_list_view, name="camps_list"),
    path("camps/create/", camps_views.camp_create_view, name="camps_create"),
    path("camps/<str:camp_id>/", camps_views.camp_detail_view, name="camps_detail"),
    path("camps/<str:camp_id>/edit/", camps_views.camp_edit_view, name="camps_edit"),
    path("camps/<str:camp_id>/delete/", camps_views.camp_delete_view, name="camps_delete"),
    path("camps/<str:camp_id>/register/", camps_views.camp_register_view, name="camps_register"),
    path("camps/registration/<str:registration_id>/attendance/", camps_views.camp_mark_attendance_view, name="camps_mark_attendance"),
    # Notifications pages
    path("notifications/", notifications_views.notification_list_view, name="notifications_list"),
    path("notifications/<str:notification_id>/read/", notifications_views.notification_mark_read_view, name="notifications_mark_read"),
    path("notifications/read-all/", notifications_views.notification_mark_all_read_view, name="notifications_mark_all_read"),
    # Reports pages
    path("reports/", reports_views.report_list_view, name="reports_list"),
    path("reports/export/<str:report_type>/", reports_views.report_export_view, name="reports_export"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

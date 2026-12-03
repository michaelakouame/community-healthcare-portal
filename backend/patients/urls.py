from django.urls import path
from patients import views

app_name = "patients"

urlpatterns = [
    path("", views.patient_list_view, name="patient_list"),
    path("register/", views.patient_register_view, name="patient_register"),
    path("<str:patient_id>/", views.patient_detail_view, name="patient_detail"),
    path("<str:patient_id>/delete/", views.patient_delete_view, name="patient_delete"),
]

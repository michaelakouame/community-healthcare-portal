from django.urls import path
from doctors import views

app_name = "doctors"

urlpatterns = [
    path("", views.doctor_list_view, name="doctor_list"),
    path("register/", views.doctor_register_view, name="doctor_register"),
    path("<str:doctor_id>/", views.doctor_detail_view, name="doctor_detail"),
    path("<str:doctor_id>/schedule/", views.doctor_schedule_view, name="doctor_schedule"),
    path("<str:doctor_id>/delete/", views.doctor_delete_view, name="doctor_delete"),
]

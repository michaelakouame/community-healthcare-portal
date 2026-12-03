from django.urls import path
from appointments import views

app_name = "appointments"

urlpatterns = [
    path("", views.appointment_list_view, name="appointment_list"),
    path("book/", views.appointment_book_view, name="appointment_book"),
    path("create/", views.appointment_create_view, name="appointment_create"),
    path("<str:appointment_id>/", views.appointment_detail_view, name="appointment_detail"),
    path("<str:appointment_id>/cancel/", views.appointment_cancel_view, name="appointment_cancel"),
    path("<str:appointment_id>/complete/", views.appointment_complete_view, name="appointment_complete"),
    path("available-slots/", views.available_slots_view, name="available_slots"),
]

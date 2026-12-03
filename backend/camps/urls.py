from django.urls import path
from camps import views

app_name = "camps"

urlpatterns = [
    path("", views.camp_list_view, name="camp_list"),
    path("create/", views.camp_create_view, name="camp_create"),
    path("<str:camp_id>/", views.camp_detail_view, name="camp_detail"),
    path("<str:camp_id>/edit/", views.camp_edit_view, name="camp_edit"),
    path("<str:camp_id>/delete/", views.camp_delete_view, name="camp_delete"),
    path("<str:camp_id>/register/", views.camp_register_view, name="camp_register"),
    path("registration/<str:registration_id>/attendance/", views.camp_mark_attendance_view, name="camp_mark_attendance"),
]

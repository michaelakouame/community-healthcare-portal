from django.urls import path
from reports import views

app_name = "reports"

urlpatterns = [
    path("", views.report_list_view, name="report_list"),
    path("export/<str:report_type>/", views.report_export_view, name="report_export"),
]

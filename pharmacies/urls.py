from django.urls import path
from . import views
from .views import MyPharmaciesView

app_name = "pharmacies"

urlpatterns = [
    path("", views.landing_view, name="landing"),
    path("my-pharmacies/", MyPharmaciesView.as_view(), name="my_pharmacies"),
    path("create-pharmacy/", views.create_pharmacy, name="create_pharmacy"),
    path("create-shift/<int:pharmacy_id>/", views.create_shift, name="create_shift"),
    path("available-shifts/", views.available_shifts, name="available_shifts"),
    path("reserve-shift/<int:shift_id>/", views.reserve_shift, name="reserve_shift"),
    path("dashboard-owner/", views.dashboard_owner, name="dashboard_owner"),
    path("dashboard-pharmacist/", views.dashboard_pharmacist, name="dashboard_pharmacist"),
    path("pharmacy/<int:pk>/", views.pharmacy_detail, name="pharmacy_detail"),
    path("shifts/", views.shift_list, name="shift_list"),
    path("shifts/<int:pk>/", views.shift_detail, name="shift_detail"),
    path("shifts/create/", views.shift_create, name="shift_create"),
    path("shifts/<int:pk>/edit/", views.shift_edit, name="shift_edit"),
    path("shifts/<int:pk>/delete/", views.shift_delete, name="shift_delete"),
]

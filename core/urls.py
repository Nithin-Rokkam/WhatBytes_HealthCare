from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (
    RegisterView, LoginView,
    PatientListCreateView, PatientDetailView,
    DoctorListCreateView, DoctorDetailView,
    MappingListCreateView, MappingByPatientView, MappingDeleteView
)

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="register"),
    path("auth/login/", LoginView.as_view(), name="login"),
    path("auth/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    path("patients/", PatientListCreateView.as_view(), name="patients"),
    path("patients/<int:pk>/", PatientDetailView.as_view(), name="patient_detail"),

    path("doctors/", DoctorListCreateView.as_view(), name="doctors"),
    path("doctors/<int:pk>/", DoctorDetailView.as_view(), name="doctor_detail"),

    path("mappings/", MappingListCreateView.as_view(), name="mappings"),
    path("mappings/<int:patient_id>/", MappingByPatientView.as_view(), name="mappings_by_patient"),
    path("mappings/delete/<int:pk>/", MappingDeleteView.as_view(), name="mapping_delete"),
]

from django.urls import path
from patients import views

urlpatterns=[
    # GET /patients/ -> List all (Admin only)
    path("",views.PatientListAPIView.as_view()),
    # GET /patients/me/ -> View own profile
    path("me/",views.PatientProfileAPIView.as_view()),
    # PUT /patients/me/update/ -> Update own profile
    path("me/update/",views.PatientUpdateProfileAPIView.as_view()),
    # DELETE /patients/5/delete/ -> Delete specific patient (Admin only)
    path("<int:pk>/delete/",views.PatientDeleteAPIView.as_view()),
]
from django.urls import path
from doctors import views

urlpatterns=[
    # GET /doctors/ -> List of all doctors
    path("",views.DoctorListAPIView.as_view()),
    # GET /doctors/me/ -> View current logged-in doctor's profile
    path("me/",views.DoctorProfileAPIView.as_view()),
    # DELETE /doctors/5/delete/ -> Admin only deletion
    path("<int:pk>/delete/",views.DoctorDeleteAPIView.as_view()),
    # PUT /doctors/me/update/ -> Update current doctor's profile
    path("me/update/",views.DoctorUpdateProfileAPIView.as_view()),
    # GET /doctors/5/ -> View specific doctor details
    path("<int:pk>/",views.DoctorDetailAPIView.as_view()),
]
from django.urls import path
from appointments import views
urlpatterns=[
    path("request/",views.AppointmentRequestAPIView.as_view()),
    path("my-appointment/",views.PatientAppointmentsAPIView.as_view()),
    path("available-requests/",views.DoctorAppointmentRequestAPIView.as_view()),
    path("approve/<int:pk>/",views.DoctorApproveAppointmentAPIView.as_view()),
    path('all/',views.AdminAppointmentListAPIView.as_view()),
]
from django.urls import path
from appointments import views
urlpatterns=[
    path("book/",views.BookAppointmentAPIView.as_view()),
    path("patient/",views.PatientAppointmentListAPIView),
    path("doctor/",views.DoctorUpdateAppointmentStatusAPIView.as_view()),
    path("doctor/<int:pk>/update/",views.DoctorUpdateAppointmentStatusAPIView.as_view()),
    path('admin/',views.AdminAppointmentListAPIView.as_view()),
]
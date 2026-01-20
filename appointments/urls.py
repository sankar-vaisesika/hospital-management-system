from django.urls import path
from appointments import views
urlpatterns=[
    #patient paths
    path("request/",views.AppointmentRequestAPIView.as_view(),name='appointment-request'),
    path("my-appointment/",views.PatientAppointmentsAPIView.as_view(),name='patient-appointments'),

    #doctor paths
    path("available-requests/",views.DoctorAppointmentRequestAPIView.as_view(),name='view-appointments'),
    path("approve/<int:pk>/",views.DoctorApproveAppointmentAPIView.as_view(),name='doctor-approve'),
    
    #admin paths
    path('all/',views.AdminAppointmentListAPIView.as_view(),name='admins-all-appointments'),
]
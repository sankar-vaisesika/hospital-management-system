from django.urls import path
from patients import views

urlpatterns=[
    path("",views.PatientListAPIView.as_view()),
    path("me/",views.PatientProfileAPIView.as_view()),
    path("me/update/",views.PatientUpdateProfileAPIView.as_view()),
    path("<int:pk>/delete/",views.PatientDeleteAPIView.as_view()),
]
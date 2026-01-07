from django.urls import path
from doctors import views

urlpatterns=[
    
    path("",views.DoctorListAPIView.as_view()),
    path("me/",views.DoctorProfileAPIView.as_view()),
    path("<int:pk>/delete/",views.DoctorDeleteAPIView.as_view()),
    path("me/update/",views.DoctorUpdateProfileAPIView.as_view()),
    path("<int:pk>/",views.DoctorDetailAPIView.as_view()),
]
from django.urls import path
from subscription import views

urlspatterns=[
    path('subscribe',views.SubscribeAPIView.as_view()),
    path('me/',views.MySubscriptionAPIView.as_view()),
]

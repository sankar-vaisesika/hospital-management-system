from django.urls import path
from subscription import views

urlpatterns=[
    path('subscribe/',views.SubscribeAPIView.as_view(),name='subscribe'),
    path('me/',views.MySubscriptionAPIView.as_view(),name='my-subscription'),
    path('all/',views.SubscriptionListAPIView.as_view(),name='all')
]

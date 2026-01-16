from django.urls import path
from .views import phone_model

urlpatterns = [
    path('phone-page/', phone_model),
]

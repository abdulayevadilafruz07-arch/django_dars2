from django.urls import path
from .views import car_name

urlpatterns = [
    path('car-name/', car_name),
]

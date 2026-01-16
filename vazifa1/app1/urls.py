from django.urls import path
from .views import name, age

urlpatterns = [
    path('name/', name),
    path('age/', age),
]
from django.urls import path
from .views import university, faculty

urlpatterns = [
    path('university/', university),
    path('faculty/', faculty),
]
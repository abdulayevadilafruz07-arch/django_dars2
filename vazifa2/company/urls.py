from django.urls import path
from .views import company_name

urlpatterns = [
    path('company-name', company_name),
]

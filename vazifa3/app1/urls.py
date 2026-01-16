from django.urls import path
from .views import book_name

urlpatterns = [
    path('book-page', book_name),
]

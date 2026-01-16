from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def phone_model(request):
    return HttpResponse('iPhone 14 Pro Max')

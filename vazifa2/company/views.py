from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def company_name(request):
    return HttpResponse('Bugatti Parts Ltd.')

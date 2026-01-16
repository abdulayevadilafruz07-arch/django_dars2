from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def university(request):
    return HttpResponse('Ozmpu Nizomiy')

def faculty(request):
    return HttpResponse('Matematika')
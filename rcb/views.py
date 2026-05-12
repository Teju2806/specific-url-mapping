from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>virat kohli</h1>')
def wicketkeeper(request):
    return HttpResponse('<h1>jitesh sharma</h1>')
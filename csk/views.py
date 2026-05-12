from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def captain(request):
    return HttpResponse('<h1>MS Dhoni</h1>')
def wicketkeeper(request):
    return HttpResponse('<h1>sanji samson</h1>')
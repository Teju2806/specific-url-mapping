from django.urls import path
from srh.views import *
app_name='anything'
urlpatterns=[
    path('captain/',captain,name='captain'),
    path('wicketkeeper/',wicketkeeper,name='wicketkeeper'),

]
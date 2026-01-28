from app1.views import *
from django.urls import path

urlpatterns=[
    path('func1/',func1,name='func1')
]
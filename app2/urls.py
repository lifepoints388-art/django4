from django.urls import path
from app2.views import *


urlpatterns=[
    path('func1/',func1,name='func1'),
]
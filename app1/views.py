from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def func1(req):
    return HttpResponse("Function 1 from app1")
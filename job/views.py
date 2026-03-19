from django.shortcuts import render
from rest_framework import viewsets
from .models import *
from .serializer import JobSerializer

# Create your views here.
class JobViewSet(viewsets.ModelViewSet):
    queryset = Job.objects.all()
    serializer_class = JobSerializer
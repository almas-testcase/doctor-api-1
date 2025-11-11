from django.shortcuts import render
from rest_framework import viewsets
from .serializers import ServiceSerializers
from .models import ServiceModel

# Create your views here.
class ServiceView(viewsets.ModelViewSet):
       queryset = ServiceModel.objects.all()  # service model theke all object ke query kore niye asbe(for GET,PUT,POST,DELETE)
       serializer_class = ServiceSerializers  # objectgoluke json e convert korbe
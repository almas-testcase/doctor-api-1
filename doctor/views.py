from django.shortcuts import render
from rest_framework import viewsets, pagination
from rest_framework import filters
from .models import DoctorModel,SpecializationModel,DesignationModel,AvailabletimeModel,Reviewmodel
from .serializers import DoctorSerializer,SpecializationSerializer,DesignationSerializer,AvailabletimeSerializer,ReviewSerializer
from rest_framework.permissions import IsAuthenticatedOrReadOnly


# Create your views here.
# page number set -> 1
class DoctorPasignation(pagination.PageNumberPagination):
    page_size = 1
    page_size_query_param = 'page_size'
    max_page_size = 100



class DoctorViewSet(viewsets.ModelViewSet):
    queryset = DoctorModel.objects.all()
    serializer_class = DoctorSerializer
    pagination_class = DoctorPasignation   # page number set -> 2


class SpecializationViewSet(viewsets.ModelViewSet):
    queryset = SpecializationModel.objects.all()
    serializer_class = SpecializationSerializer




class DesignationViewSet(viewsets.ModelViewSet):
    queryset = DesignationModel.objects.all()
    serializer_class = DesignationSerializer



# filter-1 (specific id wala available time)
class AvailableTimeForSpecificDoctor(filters.BaseFilterBackend):
    def filter_queryset(self, request, queryset, view):
        doctor_id = request.query_params.get("doctor_id")
        if doctor_id:
           return queryset.filter(doctormodel__id = doctor_id)
        return queryset



class AvailableTimeViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticatedOrReadOnly]  # secure api : unauthenticate use just only read
    queryset = AvailabletimeModel.objects.all() 
    serializer_class = AvailabletimeSerializer
    filter_backends = [AvailableTimeForSpecificDoctor]  # filter-2




class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Reviewmodel.objects.all()
    serializer_class = ReviewSerializer


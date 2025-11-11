from django.shortcuts import render
from rest_framework import viewsets
from .models import AppointmentModel
from .serializers import AppointmentSerilizers

# Create your views here.
class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = AppointmentModel.objects.all()
    serializer_class = AppointmentSerilizers

    # Custom queryset : http://127.0.0.1:8000/appointment/?patient_id=1
    def get_queryset(self):
        queryset = super().get_queryset() # 8 no line er parent ke inherit korlam
        print(self.request.query_params)
        patient_id = self.request.query_params.get('patient_id')
        if patient_id:
            queryset = queryset.filter(patient_id=patient_id)
        return queryset
from rest_framework import serializers
from .models import AppointmentModel

class AppointmentSerilizers(serializers.ModelSerializer):
    time = serializers.StringRelatedField(many=False)
    patient = serializers.StringRelatedField(many=False)
    doctor = serializers.StringRelatedField(many=False)
    class Meta:
        model = AppointmentModel
        fields = "__all__"
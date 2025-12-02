from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Certificate

class CertificateSerializer(serializers.ModelSerializer):
    file = serializers.FileField()

    class Meta:
        model = Certificate
        fields = '__all__'
        read_only_fields = ['user', 'uploaded_at']


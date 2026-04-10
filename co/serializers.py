from rest_framework import serializers
from .models import Notice, CorrespondenceLog

class NoticeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notice
        fields = '__all__'

class CorrespondenceLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = CorrespondenceLog
        fields = '__all__'

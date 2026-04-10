from rest_framework import serializers
from .models import EligibilityResult

class EligibilityResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = EligibilityResult
        fields = '__all__'

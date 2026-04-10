from rest_framework import serializers
from .models import BeneficiaryAccount, IssuanceRecord

class BeneficiaryAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = BeneficiaryAccount
        fields = '__all__'

class IssuanceRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = IssuanceRecord
        fields = '__all__'

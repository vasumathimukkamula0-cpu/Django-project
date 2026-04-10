from rest_framework import viewsets
from .models import BeneficiaryAccount, IssuanceRecord
from .serializers import BeneficiaryAccountSerializer, IssuanceRecordSerializer

class BeneficiaryAccountViewSet(viewsets.ModelViewSet):
    queryset = BeneficiaryAccount.objects.all()
    serializer_class = BeneficiaryAccountSerializer

class IssuanceRecordViewSet(viewsets.ModelViewSet):
    queryset = IssuanceRecord.objects.all()
    serializer_class = IssuanceRecordSerializer

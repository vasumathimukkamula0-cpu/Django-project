from rest_framework import viewsets
from .models import EligibilityResult
from .serializers import EligibilityResultSerializer

class EligibilityResultViewSet(viewsets.ModelViewSet):
    queryset = EligibilityResult.objects.all()
    serializer_class = EligibilityResultSerializer

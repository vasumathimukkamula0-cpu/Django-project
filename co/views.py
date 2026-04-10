from rest_framework import viewsets
from .models import Notice, CorrespondenceLog
from .serializers import NoticeSerializer, CorrespondenceLogSerializer

class NoticeViewSet(viewsets.ModelViewSet):
    queryset = Notice.objects.all()
    serializer_class = NoticeSerializer

class CorrespondenceLogViewSet(viewsets.ModelViewSet):
    queryset = CorrespondenceLog.objects.all()
    serializer_class = CorrespondenceLogSerializer

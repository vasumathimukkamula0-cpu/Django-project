from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NoticeViewSet, CorrespondenceLogViewSet

router = DefaultRouter()
router.register(r'notices', NoticeViewSet)
router.register(r'logs', CorrespondenceLogViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

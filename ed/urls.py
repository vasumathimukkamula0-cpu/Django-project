from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EligibilityResultViewSet

router = DefaultRouter()
router.register(r'results', EligibilityResultViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

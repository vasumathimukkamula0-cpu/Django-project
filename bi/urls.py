from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import BeneficiaryAccountViewSet, IssuanceRecordViewSet

router = DefaultRouter()
router.register(r'accounts', BeneficiaryAccountViewSet)
router.register(r'issuances', IssuanceRecordViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import IncomeViewSet, EducationViewSet, ChildViewSet

router = DefaultRouter()
router.register(r'incomes', IncomeViewSet)
router.register(r'education', EducationViewSet)
router.register(r'children', ChildViewSet)

urlpatterns = [
    path('', include(router.urls)),
]

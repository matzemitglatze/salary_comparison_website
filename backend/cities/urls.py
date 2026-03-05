from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CityViewSet, SalaryDataViewSet

router = DefaultRouter()
router.register(r'', CityViewSet, basename='city')
router.register(r'salary-data', SalaryDataViewSet, basename='salary-data')

urlpatterns = [
    path('', include(router.urls)),
]

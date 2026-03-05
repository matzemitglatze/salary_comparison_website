from django.urls import path
from .views import ComparisonView, StatisticsView

urlpatterns = [
    path('compare/', ComparisonView.as_view(), name='compare'),
    path('statistics/', StatisticsView.as_view(), name='statistics'),
]

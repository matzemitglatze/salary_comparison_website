from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import City, SalaryData
from .serializers import CityListSerializer, CityDetailSerializer, SalaryDataSerializer


class CityViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for cities
    List view returns simplified data, detail view includes translations and salary data
    Supports multilingual names via language parameter or Accept-Language header
    """
    queryset = City.objects.filter(is_active=True).prefetch_related('translations', 'salary_data')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['country']
    search_fields = ['name', 'country']
    ordering_fields = ['name', 'cost_of_living_index', 'rent_index']
    ordering = ['name']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return CityListSerializer
        return CityDetailSerializer
    
    def get_serializer_context(self):
        """Add language context for multilingual support"""
        context = super().get_serializer_context()
        
        # Get language from query parameter first, then from Accept-Language header
        language = self.request.query_params.get('lang')
        if not language:
            # Parse Accept-Language header
            accept_language = self.request.headers.get('Accept-Language', '')
            if accept_language:
                # Extract first language code (e.g., 'de-DE,de;q=0.9,en;q=0.8' -> 'de')
                language = accept_language.split(',')[0].split('-')[0].split(';')[0]
        
        # Default to English if no language specified or invalid
        if language not in ['de', 'en', 'fr', 'es']:
            language = 'en'
            
        context['language'] = language
        return context


class SalaryDataViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for salary data
    """
    queryset = SalaryData.objects.select_related('city')
    serializer_class = SalaryDataSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter]
    filterset_fields = ['city', 'experience_level', 'currency']
    search_fields = ['job_title']

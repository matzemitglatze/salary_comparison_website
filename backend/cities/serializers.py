from rest_framework import serializers
from .models import City, CityTranslation, SalaryData


class CityTranslationSerializer(serializers.ModelSerializer):
    language_code = serializers.CharField(source='language.code', read_only=True)
    
    class Meta:
        model = CityTranslation
        fields = ['id', 'language_code', 'name', 'country', 'description', 'highlights']


class SalaryDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryData
        fields = ['id', 'job_title', 'experience_level', 'salary_min', 'salary_max', 
                  'salary_avg', 'currency', 'source', 'source_url']


class CityListSerializer(serializers.ModelSerializer):
    """Simplified serializer for list view with multilingual support"""
    name = serializers.SerializerMethodField()
    country = serializers.SerializerMethodField()
    
    class Meta:
        model = City
        fields = ['id', 'name', 'country', 'cost_of_living_index', 'rent_index', 
                  'image', 'latitude', 'longitude']
    
    def get_name(self, obj):
        """Get translated city name based on current language"""
        language_code = self.context.get('language', 'en')
        translation = obj.translations.filter(language__code=language_code).first()
        if translation and translation.name:
            return translation.name
        return obj.name  # Fallback to original name
    
    def get_country(self, obj):
        """Get translated country name based on current language"""
        language_code = self.context.get('language', 'en')
        translation = obj.translations.filter(language__code=language_code).first()
        if translation and translation.country:
            return translation.country
        return obj.country  # Fallback to original country


class CityDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer with translations and salary data"""
    translations = CityTranslationSerializer(many=True, read_only=True)
    salary_data = SalaryDataSerializer(many=True, read_only=True)
    name = serializers.SerializerMethodField()
    country = serializers.SerializerMethodField()
    
    class Meta:
        model = City
        fields = ['id', 'name', 'country', 'latitude', 'longitude', 'image',
                  'cost_of_living_index', 'rent_index', 'cost_of_living_plus_rent_index',
                  'groceries_index', 'restaurant_price_index', 'local_purchasing_power_index',
                  'average_tax_rate', 'is_active', 'created_at', 'updated_at',
                  'translations', 'salary_data']
    
    def get_name(self, obj):
        """Get translated city name based on current language"""
        language_code = self.context.get('language', 'en')
        translation = obj.translations.filter(language__code=language_code).first()
        if translation and translation.name:
            return translation.name
        return obj.name  # Fallback to original name
    
    def get_country(self, obj):
        """Get translated country name based on current language"""
        language_code = self.context.get('language', 'en')
        translation = obj.translations.filter(language__code=language_code).first()
        if translation and translation.country:
            return translation.country
        return obj.country  # Fallback to original country

from rest_framework import serializers
from cities.models import City
from cities.serializers import CityListSerializer


class ComparisonRequestSerializer(serializers.Serializer):
    """Serializer for comparison request"""
    city_ids = serializers.ListField(
        child=serializers.IntegerField(),
        min_length=2,
        max_length=4,
        help_text="List of 2-4 city IDs to compare"
    )
    job_title = serializers.CharField(required=False, allow_blank=True)
    experience_level = serializers.CharField(required=False, allow_blank=True)
    annual_salary = serializers.DecimalField(
        max_digits=12,
        decimal_places=2,
        required=False,
        help_text="Annual gross salary in EUR"
    )
    calculation_mode = serializers.ChoiceField(
        choices=[('compare', 'Compare Salaries'), ('reverse', 'Required Salary')],
        default='compare',
        required=False,
        help_text="Calculation mode: compare existing salaries or calculate required salaries"
    )
    base_city_id = serializers.IntegerField(
        required=False,
        help_text="Explicit base city ID for reverse calculations"
    )


class CityComparisonSerializer(serializers.Serializer):
    """Serializer for individual city comparison result"""
    city = CityListSerializer()
    
    # Cost of living metrics
    cost_of_living_index = serializers.DecimalField(max_digits=6, decimal_places=2)
    rent_index = serializers.DecimalField(max_digits=6, decimal_places=2)
    combined_index = serializers.DecimalField(max_digits=6, decimal_places=2)
    
    # Salary calculations (if provided)
    gross_salary = serializers.DecimalField(max_digits=12, decimal_places=2, required=False)
    net_salary = serializers.DecimalField(max_digits=12, decimal_places=2, required=False)
    adjusted_salary = serializers.DecimalField(max_digits=12, decimal_places=2, required=False)
    purchasing_power = serializers.DecimalField(max_digits=12, decimal_places=2, required=False)
    required_salary = serializers.DecimalField(max_digits=12, decimal_places=2, required=False)
    
    # Percentage differences from base city
    cost_difference_percent = serializers.DecimalField(max_digits=6, decimal_places=2, required=False)
    purchasing_power_difference_percent = serializers.DecimalField(max_digits=6, decimal_places=2, required=False)


class ComparisonResultSerializer(serializers.Serializer):
    """Serializer for complete comparison result"""
    cities = CityComparisonSerializer(many=True)
    base_city_id = serializers.IntegerField()
    summary = serializers.DictField()

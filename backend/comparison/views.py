from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from decimal import Decimal
from cities.models import City
from cities.serializers import CityListSerializer
from .serializers import ComparisonRequestSerializer, ComparisonResultSerializer


class ComparisonView(APIView):
    """
    API endpoint for city comparison
    POST: Compare multiple cities with optional salary calculation
    Supports multilingual city/country names via language parameter or Accept-Language header
    """
    
    def get_language_context(self, request):
        """Extract language context from request"""
        # Get language from query parameter first, then from Accept-Language header
        language = request.query_params.get('lang')
        if not language:
            # Parse Accept-Language header
            accept_language = request.headers.get('Accept-Language', '')
            if accept_language:
                # Extract first language code (e.g., 'de-DE,de;q=0.9,en;q=0.8' -> 'de')
                language = accept_language.split(',')[0].split('-')[0].split(';')[0]
        
        # Default to English if no language specified or invalid
        if language not in ['de', 'en', 'fr', 'es']:
            language = 'en'
            
        return language
    
    def post(self, request):
        # Validate input
        serializer = ComparisonRequestSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        data = serializer.validated_data
        city_ids = data['city_ids']
        annual_salary = data.get('annual_salary')
        calculation_mode = data.get('calculation_mode', 'compare')
        explicit_base_city_id = data.get('base_city_id')
        
        # Fetch cities
        cities = City.objects.filter(id__in=city_ids, is_active=True)
        if cities.count() != len(city_ids):
            return Response(
                {"error": "One or more cities not found or inactive"},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # Determine base city
        if explicit_base_city_id:
            try:
                base_city = cities.get(id=explicit_base_city_id)
            except City.DoesNotExist:
                return Response(
                    {"error": "Base city not found in selected cities"},
                    status=status.HTTP_400_BAD_REQUEST
                )
        else:
            # Use first city as base for comparison
            base_city = cities[0]
        
        # Get language context for multilingual support
        language = self.get_language_context(request)
        serializer_context = {
            'request': request,
            'language': language
        }
        
        # Calculate comparison results
        comparison_results = []
        for city in cities:
            # Use CityListSerializer to get translated names
            city_serializer = CityListSerializer(city, context=serializer_context)
            
            result = {
                'city': city_serializer.data,
                'cost_of_living_index': float(city.cost_of_living_index),
                'rent_index': float(city.rent_index),
                'combined_index': float(city.cost_of_living_plus_rent_index),
            }
            
            # Calculate salary-based metrics if salary provided
            if annual_salary:
                if calculation_mode == 'reverse':
                    # Reverse calculation: calculate required salary to maintain same purchasing power
                    if city.id == base_city.id:
                        # Base city: show the input salary
                        gross_salary = Decimal(str(annual_salary))
                        tax_rate = city.average_tax_rate / Decimal('100')
                        net_salary = gross_salary * (Decimal('1') - tax_rate)
                        adjusted_salary = net_salary / (city.cost_of_living_index / Decimal('100'))
                        purchasing_power = adjusted_salary
                        required_salary = gross_salary
                    else:
                        # Other cities: calculate required gross salary
                        base_tax_rate = base_city.average_tax_rate / Decimal('100')
                        base_net = Decimal(str(annual_salary)) * (Decimal('1') - base_tax_rate)
                        base_purchasing_power = base_net / (base_city.cost_of_living_index / Decimal('100'))
                        
                        # Required net salary to maintain same purchasing power
                        required_net = base_purchasing_power * (city.cost_of_living_index / Decimal('100'))
                        tax_rate = city.average_tax_rate / Decimal('100')
                        required_gross = required_net / (Decimal('1') - tax_rate)
                        
                        gross_salary = required_gross
                        net_salary = required_net
                        adjusted_salary = base_purchasing_power
                        purchasing_power = base_purchasing_power
                        required_salary = required_gross
                else:
                    # Normal comparison mode
                    gross_salary = Decimal(str(annual_salary))
                    tax_rate = city.average_tax_rate / Decimal('100')
                    net_salary = gross_salary * (Decimal('1') - tax_rate)
                    
                    # Adjusted for cost of living
                    adjusted_salary = net_salary / (city.cost_of_living_index / Decimal('100'))
                    purchasing_power = adjusted_salary
                    required_salary = None
                
                result.update({
                    'gross_salary': float(gross_salary),
                    'net_salary': float(net_salary),
                    'adjusted_salary': float(adjusted_salary),
                    'purchasing_power': float(purchasing_power),
                })
                
                if calculation_mode == 'reverse' and required_salary is not None:
                    result['required_salary'] = float(required_salary)
                
                # Calculate percentage differences from base city
                if city.id != base_city.id:
                    base_cost = base_city.cost_of_living_plus_rent_index
                    cost_diff = ((city.cost_of_living_plus_rent_index - base_cost) / base_cost) * Decimal('100')
                    result['cost_difference_percent'] = float(cost_diff)
                    
                    # Calculate base city purchasing power for comparison
                    base_net = gross_salary * (Decimal('1') - (base_city.average_tax_rate / Decimal('100')))
                    base_purchasing_power = base_net / (base_city.cost_of_living_index / Decimal('100'))
                    
                    pp_diff = ((purchasing_power - base_purchasing_power) / base_purchasing_power) * Decimal('100')
                    result['purchasing_power_difference_percent'] = float(pp_diff)
            
            comparison_results.append(result)
        
        # Create summary with translated city names
        base_city_serializer = CityListSerializer(base_city, context=serializer_context)
        lowest_cost_result = min(comparison_results, key=lambda x: x['combined_index'])
        highest_cost_result = max(comparison_results, key=lambda x: x['combined_index'])
        
        summary = {
            'total_cities': len(comparison_results),
            'base_city': base_city_serializer.data['name'],
            'lowest_cost_city': lowest_cost_result['city']['name'],
            'highest_cost_city': highest_cost_result['city']['name'],
        }
        
        if annual_salary:
            if calculation_mode == 'reverse':
                # In reverse mode, show cities with lowest/highest required salary
                # (purchasing power is constant by design, so that's not relevant)
                lowest_salary_result = min(
                    comparison_results,
                    key=lambda x: x.get('required_salary', float('inf'))
                )
                highest_salary_result = max(
                    comparison_results,
                    key=lambda x: x.get('required_salary', 0)
                )
                summary['lowest_salary_city'] = lowest_salary_result['city']['name']
                summary['highest_salary_city'] = highest_salary_result['city']['name']
                summary['lowest_required_salary'] = lowest_salary_result.get('required_salary')
                summary['highest_required_salary'] = highest_salary_result.get('required_salary')
            else:
                # In compare mode, show best purchasing power
                best_pp_result = max(
                    comparison_results,
                    key=lambda x: x.get('purchasing_power', 0)
                )
                summary['best_purchasing_power_city'] = best_pp_result['city']['name']
        
        response_data = {
            'cities': comparison_results,
            'base_city_id': base_city.id,
            'summary': summary
        }
        
        return Response(response_data, status=status.HTTP_200_OK)


class StatisticsView(APIView):
    """
    API endpoint for global statistics
    GET: Return overview statistics
    """
    
    def get(self, request):
        cities = City.objects.filter(is_active=True)
        
        if not cities.exists():
            return Response(
                {"message": "No cities available yet"},
                status=status.HTTP_200_OK
            )
        
        stats = {
            'total_cities': cities.count(),
            'avg_cost_of_living_index': float(cities.aggregate(
                avg=models.Avg('cost_of_living_index')
            )['avg'] or 0),
            'avg_rent_index': float(cities.aggregate(
                avg=models.Avg('rent_index')
            )['avg'] or 0),
            'countries': list(cities.values_list('country', flat=True).distinct().order_by('country')),
            'most_expensive_city': {
                'name': cities.order_by('-cost_of_living_plus_rent_index').first().name,
                'index': float(cities.order_by('-cost_of_living_plus_rent_index').first().cost_of_living_plus_rent_index)
            },
            'least_expensive_city': {
                'name': cities.order_by('cost_of_living_plus_rent_index').first().name,
                'index': float(cities.order_by('cost_of_living_plus_rent_index').first().cost_of_living_plus_rent_index)
            },
        }
        
        return Response(stats, status=status.HTTP_200_OK)


# Import models for StatisticsView
from django.db import models

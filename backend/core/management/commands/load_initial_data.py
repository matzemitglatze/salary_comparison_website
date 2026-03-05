import json
import os
from django.core.management.base import BaseCommand
from django.conf import settings
from cities.models import City, CityTranslation
from core.models import Language


class Command(BaseCommand):
    help = 'Load initial data from fixtures/initial_data.json'

    def handle(self, *args, **options):
        fixture_path = os.path.join(settings.BASE_DIR, 'fixtures', 'initial_data.json')
        
        if not os.path.exists(fixture_path):
            self.stdout.write(
                self.style.ERROR(f'Fixture file not found: {fixture_path}')
            )
            return

        with open(fixture_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Load languages
        languages_created = 0
        for lang_data in data.get('languages', []):
            language, created = Language.objects.get_or_create(
                code=lang_data['code'],
                defaults={'name': lang_data['name']}
            )
            if created:
                languages_created += 1
                self.stdout.write(f'Created language: {language}')

        # Load cities
        cities_created = 0
        translations_created = 0
        for city_data in data.get('cities', []):
            # Create a copy of city data without translations
            city_fields = {k: v for k, v in city_data.items() if k != 'translations'}
            
            city, created = City.objects.get_or_create(
                name=city_fields['name'],
                country=city_fields['country'],
                defaults=city_fields
            )
            if created:
                cities_created += 1
                self.stdout.write(f'Created city: {city}')
            
            # Handle translations
            translations_data = city_data.get('translations', {})
            if translations_data:
                for lang_code, translation_data in translations_data.items():
                    try:
                        language = Language.objects.get(code=lang_code)
                        translation, trans_created = CityTranslation.objects.get_or_create(
                            city=city,
                            language=language,
                            defaults={
                                'name': translation_data.get('name', ''),
                                'country': translation_data.get('country', ''),
                                'description': translation_data.get('description', ''),
                                'highlights': translation_data.get('highlights', '')
                            }
                        )
                        if trans_created:
                            translations_created += 1
                            self.stdout.write(f'  Created translation: {lang_code} - {translation.name}, {translation.country}')
                    except Language.DoesNotExist:
                        self.stdout.write(f'  Warning: Language {lang_code} not found, skipping translation')

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully loaded initial data: '
                f'{languages_created} languages, {cities_created} cities, {translations_created} translations created'
            )
        )
        
        total_cities = City.objects.count()
        total_languages = Language.objects.count()
        self.stdout.write(f'Total in database: {total_languages} languages, {total_cities} cities')
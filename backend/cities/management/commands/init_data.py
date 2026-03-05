from django.core.management.base import BaseCommand
from django.utils import timezone
from core.models import Language
from cities.models import City, CityTranslation, SalaryData


class Command(BaseCommand):
    help = 'Initialize database with sample cities and salary data'

    def handle(self, *args, **options):
        self.stdout.write('Initializing languages...')
        
        # Create languages
        de, _ = Language.objects.get_or_create(
            code='de',
            defaults={
                'name': 'Deutsch',
                'native_name': 'Deutsch',
                'flag': '🇩🇪',
                'is_default': True,
                'is_active': True,
                'order': 1
            }
        )
        
        en, _ = Language.objects.get_or_create(
            code='en',
            defaults={
                'name': 'English',
                'native_name': 'English',
                'flag': '🇺🇸',
                'is_default': False,
                'is_active': True,
                'order': 2
            }
        )
        
        fr, _ = Language.objects.get_or_create(
            code='fr',
            defaults={
                'name': 'Français',
                'native_name': 'Français',
                'flag': '🇫🇷',
                'is_default': False,
                'is_active': True,
                'order': 3
            }
        )
        
        es, _ = Language.objects.get_or_create(
            code='es',
            defaults={
                'name': 'Español',
                'native_name': 'Español',
                'flag': '🇪🇸',
                'is_default': False,
                'is_active': True,
                'order': 4
            }
        )
        
        self.stdout.write(self.style.SUCCESS(f'Created {Language.objects.count()} languages'))
        
        # Create sample cities
        self.stdout.write('Creating sample cities...')
        
        # Munich
        munich, created = City.objects.get_or_create(
            name='München',
            country='Deutschland',
            defaults={
                'latitude': 48.1351,
                'longitude': 11.5820,
                'cost_of_living_index': 74.5,
                'rent_index': 45.2,
                'cost_of_living_plus_rent_index': 61.2,
                'groceries_index': 68.9,
                'restaurant_price_index': 71.5,
                'local_purchasing_power_index': 125.3,
                'average_tax_rate': 42.0,
                'is_active': True
            }
        )
        
        if created:
            CityTranslation.objects.create(
                city=munich,
                language=de,
                description='München ist die Hauptstadt Bayerns und bekannt für hohe Lebensqualität.',
                highlights='Tech-Hub, Oktoberfest, BMW & Siemens Hauptsitz'
            )
            CityTranslation.objects.create(
                city=munich,
                language=en,
                description='Munich is the capital of Bavaria and known for high quality of life.',
                highlights='Tech hub, Oktoberfest, BMW & Siemens headquarters'
            )
        
        # Berlin
        berlin, created = City.objects.get_or_create(
            name='Berlin',
            country='Deutschland',
            defaults={
                'latitude': 52.5200,
                'longitude': 13.4050,
                'cost_of_living_index': 67.8,
                'rent_index': 38.5,
                'cost_of_living_plus_rent_index': 54.5,
                'groceries_index': 62.3,
                'restaurant_price_index': 65.2,
                'local_purchasing_power_index': 118.7,
                'average_tax_rate': 42.0,
                'is_active': True
            }
        )
        
        if created:
            CityTranslation.objects.create(
                city=berlin,
                language=de,
                description='Berlin ist die Hauptstadt Deutschlands mit vielfältiger Kultur und Start-up-Szene.',
                highlights='Start-ups, Kultur, niedrigere Lebenshaltungskosten'
            )
        
        # Zürich
        zurich, created = City.objects.get_or_create(
            name='Zürich',
            country='Schweiz',
            defaults={
                'latitude': 47.3769,
                'longitude': 8.5417,
                'cost_of_living_index': 125.8,
                'rent_index': 67.3,
                'cost_of_living_plus_rent_index': 98.9,
                'groceries_index': 123.5,
                'restaurant_price_index': 131.2,
                'local_purchasing_power_index': 152.4,
                'average_tax_rate': 22.0,
                'is_active': True
            }
        )
        
        # London
        london, created = City.objects.get_or_create(
            name='London',
            country='Vereinigtes Königreich',
            defaults={
                'latitude': 51.5074,
                'longitude': -0.1278,
                'cost_of_living_index': 85.3,
                'rent_index': 64.5,
                'cost_of_living_plus_rent_index': 76.2,
                'groceries_index': 78.9,
                'restaurant_price_index': 88.4,
                'local_purchasing_power_index': 105.8,
                'average_tax_rate': 35.0,
                'is_active': True
            }
        )
        
        # Add more cities...
        # Paris, Amsterdam, Barcelona, etc.
        
        self.stdout.write(self.style.SUCCESS(f'Created {City.objects.count()} cities'))
        
        # Add sample salary data
        self.stdout.write('Adding sample salary data...')
        
        # Software Engineer salaries for Munich
        SalaryData.objects.get_or_create(
            city=munich,
            job_title='Software Engineer',
            experience_level='entry',
            defaults={
                'salary_min': 45000,
                'salary_max': 55000,
                'salary_avg': 50000,
                'currency': 'EUR',
                'source': 'Sample Data'
            }
        )
        
        SalaryData.objects.get_or_create(
            city=munich,
            job_title='Software Engineer',
            experience_level='mid',
            defaults={
                'salary_min': 60000,
                'salary_max': 80000,
                'salary_avg': 70000,
                'currency': 'EUR',
                'source': 'Sample Data'
            }
        )
        
        SalaryData.objects.get_or_create(
            city=munich,
            job_title='Software Engineer',
            experience_level='senior',
            defaults={
                'salary_min': 80000,
                'salary_max': 110000,
                'salary_avg': 95000,
                'currency': 'EUR',
                'source': 'Sample Data'
            }
        )
        
        self.stdout.write(self.style.SUCCESS('✓ Database initialization complete!'))

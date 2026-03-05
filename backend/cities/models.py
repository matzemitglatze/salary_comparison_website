from django.db import models
from core.models import Language


class City(models.Model):
    """City model with cost of living data"""
    name = models.CharField(max_length=200, verbose_name="Stadt")
    country = models.CharField(max_length=100, verbose_name="Land")
    
    # Geographic data
    latitude = models.DecimalField(max_digits=10, decimal_places=8, null=True, blank=True, verbose_name="Breitengrad")
    longitude = models.DecimalField(max_digits=11, decimal_places=8, null=True, blank=True, verbose_name="Längengrad")
    
    # Cost of living indices (base 100 = New York)
    cost_of_living_index = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Lebenshaltungskosten-Index")
    rent_index = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Miet-Index")
    cost_of_living_plus_rent_index = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Lebenshaltung + Miete Index")
    groceries_index = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Lebensmittel-Index")
    restaurant_price_index = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Restaurant-Preis-Index")
    local_purchasing_power_index = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Lokale Kaufkraft-Index")
    
    # Tax information
    average_tax_rate = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Durchschnittlicher Steuersatz (%)")
    
    # Meta
    is_active = models.BooleanField(default=True, verbose_name="Aktiv")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Erstellt am")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Aktualisiert am")
    
    # Image
    image = models.ImageField(upload_to='cities/', null=True, blank=True, verbose_name="Stadt-Bild")
    
    class Meta:
        verbose_name = "Stadt"
        verbose_name_plural = "Städte"
        ordering = ['country', 'name']
        unique_together = ['name', 'country']

    def __str__(self):
        return f"{self.name}, {self.country}"


class CityTranslation(models.Model):
    """Multilingual translations for cities"""
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='translations')
    language = models.ForeignKey(Language, on_delete=models.CASCADE)
    
    # Translated names
    name = models.CharField(max_length=200, verbose_name="Stadtname", blank=True, help_text="Übersetzter Stadtname")
    country = models.CharField(max_length=100, verbose_name="Landname", blank=True, help_text="Übersetzter Landname")
    
    description = models.TextField(verbose_name="Beschreibung", blank=True)
    highlights = models.TextField(verbose_name="Highlights", blank=True, help_text="Wichtige Punkte über die Stadt")
    
    class Meta:
        verbose_name = "Stadt-Übersetzung"
        verbose_name_plural = "Stadt-Übersetzungen"
        unique_together = ['city', 'language']

    def __str__(self):
        return f"{self.city.name} - {self.language.code}"


class SalaryData(models.Model):
    """Salary data for specific job titles and experience levels"""
    city = models.ForeignKey(City, on_delete=models.CASCADE, related_name='salary_data')
    job_title = models.CharField(max_length=200, verbose_name="Jobtitel")
    
    EXPERIENCE_CHOICES = [
        ('entry', 'Berufseinsteiger (0-2 Jahre)'),
        ('junior', 'Junior (2-5 Jahre)'),
        ('mid', 'Mittleres Level (5-10 Jahre)'),
        ('senior', 'Senior (10-15 Jahre)'),
        ('lead', 'Lead/Principal (15+ Jahre)'),
    ]
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, verbose_name="Erfahrungslevel")
    
    # Salary range in local currency
    salary_min = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Gehalt Minimum")
    salary_max = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Gehalt Maximum")
    salary_avg = models.DecimalField(max_digits=12, decimal_places=2, verbose_name="Durchschnittsgehalt")
    currency = models.CharField(max_length=3, default='EUR', verbose_name="Währung")
    
    # Data source
    source = models.CharField(max_length=200, verbose_name="Datenquelle", blank=True)
    source_url = models.URLField(verbose_name="Quellen-URL", blank=True)
    
    # Meta
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Erstellt am")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Aktualisiert am")
    
    class Meta:
        verbose_name = "Gehaltsdaten"
        verbose_name_plural = "Gehaltsdaten"
        ordering = ['city', 'job_title', 'experience_level']

    def __str__(self):
        return f"{self.job_title} ({self.experience_level}) in {self.city.name}"

from django.contrib import admin
from .models import City, CityTranslation, SalaryData


class CityTranslationInline(admin.TabularInline):
    model = CityTranslation
    extra = 1


class SalaryDataInline(admin.TabularInline):
    model = SalaryData
    extra = 0
    fields = ('job_title', 'experience_level', 'salary_avg', 'currency')


@admin.register(City)
class CityAdmin(admin.ModelAdmin):
    list_display = ('name', 'country', 'cost_of_living_index', 'rent_index', 'is_active', 'updated_at')
    list_filter = ('is_active', 'country')
    search_fields = ('name', 'country')
    inlines = [CityTranslationInline, SalaryDataInline]
    fieldsets = (
        ('Grundinformationen', {
            'fields': ('name', 'country', 'image', 'is_active')
        }),
        ('Geografische Daten', {
            'fields': ('latitude', 'longitude')
        }),
        ('Lebenshaltungskosten-Indizes', {
            'fields': ('cost_of_living_index', 'rent_index', 'cost_of_living_plus_rent_index',
                      'groceries_index', 'restaurant_price_index', 'local_purchasing_power_index')
        }),
        ('Steuern', {
            'fields': ('average_tax_rate',)
        }),
    )


@admin.register(SalaryData)
class SalaryDataAdmin(admin.ModelAdmin):
    list_display = ('city', 'job_title', 'experience_level', 'salary_avg', 'currency', 'updated_at')
    list_filter = ('experience_level', 'city__country', 'currency')
    search_fields = ('job_title', 'city__name')
    ordering = ('-updated_at',)

from django.contrib import admin
from .models import Language


@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ('flag', 'name', 'native_name', 'code', 'is_default', 'is_active', 'order')
    list_filter = ('is_active', 'is_default')
    search_fields = ('name', 'code', 'native_name')
    ordering = ('order', 'name')

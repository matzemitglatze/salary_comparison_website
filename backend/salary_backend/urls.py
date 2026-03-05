"""
URL configuration for salary_comparison project.
"""
from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from .media_views import serve_media

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),
    path('api/cities/', include('cities.urls')),
    path('api/comparison/', include('comparison.urls')),
    # Serve media files (also in production)
    re_path(r'^media/(?P<path>.*)$', serve_media, name='media'),
]

# Additional static files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

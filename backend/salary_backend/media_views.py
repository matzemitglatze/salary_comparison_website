import os
from django.http import HttpResponse, Http404
from django.conf import settings
from django.views.static import serve
from django.views.decorators.cache import cache_control
from django.views.decorators.http import require_GET

@require_GET
@cache_control(max_age=31536000)  # 1 year cache
def serve_media(request, path):
    """
    Serve media files in production.
    This replaces the static() URL pattern that only works in DEBUG mode.
    """
    return serve(request, path, document_root=settings.MEDIA_ROOT)

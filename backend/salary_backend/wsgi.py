"""
WSGI config for salary_comparison project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'salary_backend.settings')

application = get_wsgi_application()

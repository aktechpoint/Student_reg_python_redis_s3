"""
WSGI config for abhisekit project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'abhisekit.settings')

application = get_wsgi_application()

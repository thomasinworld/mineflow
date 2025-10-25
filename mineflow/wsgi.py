"""
WSGI config for mineflow project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mineflow.settings')

application = get_wsgi_application()


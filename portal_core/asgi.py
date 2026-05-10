"""
ASGI config for the Zenith project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portal_core.settings')

application = get_asgi_application()

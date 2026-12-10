"""
<<<<<<< HEAD
ASGI config for sos project.
=======
ASGI config for SOS project.
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sos.settings')

application = get_asgi_application()

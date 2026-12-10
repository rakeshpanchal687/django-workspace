"""
<<<<<<< HEAD
WSGI config for sos project.
=======
WSGI config for SOS project.
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sos.settings')

application = get_wsgi_application()

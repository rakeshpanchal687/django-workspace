"""
<<<<<<< HEAD
URL configuration for sos project.
=======
URL configuration for SOS project.
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

<<<<<<< HEAD
urlpatterns = [
    path('admin/', admin.site.urls),
    path('ors/', include('ors.urls')),
    path('', include('ors.urls'))
=======
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('ors.urls')),
    path('ors/', include('ors.urls'))
>>>>>>> 6c123f79b96a2c4e81d089ef36805412300a59fb
]

# UBICACIÓN: mi_proyecto/urls.py
from django.contrib import admin
from django.urls import path, include
from gestion import views as gestion_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),
    path('registro/', gestion_views.registro, name='registro'),
    path('', include('gestion.urls')),
]
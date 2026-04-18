from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from .models import Proyecto

class GestionTests(TestCase):
    def setUp(self):
        """Configuración inicial para las pruebas"""
        self.user = User.objects.create_user(username='testuser', password='password123')
        self.proyecto = Proyecto.objects.create(
            nombre="Proyecto de Prueba",
            descripcion="Descripción de prueba",
            usuario=self.user
        )

    # --- PRUEBAS DE MODELOS ---
    def test_creacion_proyecto(self):
        """Verifica que el proyecto se cree correctamente"""
        self.assertEqual(self.proyecto.nombre, "Proyecto de Prueba")
        self.assertEqual(self.proyecto.usuario.username, "testuser")

    # --- PRUEBAS DE VISTAS Y SEGURIDAD ---
    def test_acceso_home_anonimo(self):
        """Verifica que un usuario no logueado sea redirigido al login"""
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 302)  # Redirección
        self.assertIn('/accounts/login/', response.url)

    def test_acceso_home_autenticado(self):
        """Verifica que un usuario logueado pueda ver el home"""
        self.client.login(username='testuser', password='password123')
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Proyecto de Prueba")


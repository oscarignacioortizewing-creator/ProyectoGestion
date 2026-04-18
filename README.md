# 🚀 GestiónPro - Sistema de Gestión de Operaciones

![Django](https://img.shields.io/badge/Django-4.2+-092e20?style=for-the-badge&logo=django&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-3776ab?style=for-the-badge&logo=python&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5-7952b3?style=for-the-badge&logo=bootstrap&logoColor=white)

Sistema integral desarrollado en **Django 4.2+** para la administración de proyectos, seguimiento de tareas y control de pedidos de usuario. Este proyecto implementa un flujo **CRUD completo** con seguridad basada en sesiones y diseño responsivo.

---

## 📋 Características Principales

* **Autenticación Completa:** Registro, inicio y cierre de sesión de usuarios.
* **Gestión de Proyectos:** CRUD completo de proyectos vinculados al usuario logueado.
* **Seguimiento de Tareas:** Vinculación de tareas específicas a proyectos (Relación One-to-Many).
* **Control de Pedidos:** Módulo para la gestión de órdenes de compra y productos.
* **Interfaz Moderna:** Diseño basado en **Bootstrap 5** con componentes visuales responsivos.

---

## 🏗️ Estructura del Proyecto

```text
ProyectoGestion/
├── gestion/                # Aplicación principal
│   ├── migrations/         # Historial de versiones de BD
│   ├── templates/          # Plantillas de la aplicación
│   │   └── gestion/        # home.html, proyecto_confirm_delete.html, etc.
│   ├── forms.py            # ModelForms (Proyecto, Tarea y Pedido)
│   ├── models.py           # Modelos: Proyecto, Tarea y Pedido
│   └── views.py            # Lógica de negocio (CBV)
├── mi_proyecto/            # Configuración global
│   ├── settings.py         # Configuración de Auth, DB y Apps
│   └── urls.py             # Enrutador principal
└── manage.py               # Comando de gestión de Django

🛠️ Instalación y Ejecución

Sigue estos pasos para poner en marcha el proyecto:

Clonar el repositorio y situarse en la carpeta raíz.

Crear y activar un entorno virtual:

Bash

python -m venv venv

# Activar en Windows:.\venv\Scripts\activate

# Activar en macOS/Linux:source venv/bin/activate

Instalar dependencias necesarias:

Bash
pip install django django-bootstrap5

Realizar Migraciones:

Bash
python manage.py makemigrations
python manage.py migrate

Crear un Superusuario (Acceso /admin/):

Bash
python manage.py createsuperuser

Iniciar el servidor:

Bash
python manage.py runserver


🧪 Pruebas de Funcionamiento

Pruebas Unitarias

Ejecuta el siguiente comando para verificar el sistema:

Bash
python manage.py test gestion 

Flujo de Verificación Manual

1. Registrarse en /registro/.

2. Iniciar sesión y crear un nuevo proyecto desde el panel principal.

3. Editar y eliminar registros para validar el flujo CRUD.

4. Crear una tarea vinculada al proyecto para validar la integridad referencial.

🔐 Seguridad Implementada

Protección de Vistas: Uso de LoginRequiredMixin para restringir el acceso a usuarios no autenticados.

Privacidad de Datos: Los usuarios solo pueden gestionar sus propios registros mediante el filtrado de get_queryset.

Seguridad Web: Implementación obligatoria de CSRF Tokens y validación de integridad vía ModelForm.

Evaluación Final - Módulo de Programación Python
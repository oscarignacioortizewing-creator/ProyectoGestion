from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('proyecto/nuevo/', views.ProyectoCreateView.as_view(), name='nuevo_proyecto'),
    path('tarea/nuevo/', views.TareaCreateView.as_view(), name='nueva_tarea'),
    path('pedido/nuevo/', views.PedidoCreateView.as_view(), name='nuevo_pedido'),
    
    # NUEVAS RUTAS (Estas corrigen el error NoReverseMatch)
    path('proyecto/editar/<int:pk>/', views.ProyectoUpdateView.as_view(), name='editar_proyecto'),
    path('proyecto/eliminar/<int:pk>/', views.ProyectoDeleteView.as_view(), name='eliminar_proyecto'),
]

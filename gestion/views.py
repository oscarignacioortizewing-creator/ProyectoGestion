# UBICACIÓN: gestion/views.py
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, CreateView
from django.urls import reverse_lazy
from .models import Proyecto, Pedido, Tarea
from .forms import RegistroForm, ProyectoForm, PedidoForm
from django import forms

# 1. FORMULARIO DE TAREA CORREGIDO (Sin el campo 'descripcion')
class TareaForm(forms.ModelForm):
    class Meta:
        model = Tarea
        fields = ['proyecto', 'titulo', 'completada'] # Solo estos 3 existen
        widgets = {
            'proyecto': forms.Select(attrs={'class': 'form-control'}),
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej: Revisar documentación'}),
            'completada': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

# 2. VISTAS BASADAS EN CLASES
class HomeView(LoginRequiredMixin, ListView):
    model = Proyecto
    template_name = 'gestion/home.html'
    context_object_name = 'proyectos'
    def get_queryset(self):
        return Proyecto.objects.filter(usuario=self.request.user)

class ProyectoCreateView(LoginRequiredMixin, CreateView):
    model = Proyecto
    form_class = ProyectoForm
    template_name = 'gestion/proyecto_form.html'
    success_url = reverse_lazy('home')
    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)

class TareaCreateView(LoginRequiredMixin, CreateView):
    model = Tarea
    form_class = TareaForm
    template_name = 'gestion/tarea_form.html'
    success_url = reverse_lazy('home')

class PedidoCreateView(LoginRequiredMixin, CreateView):
    model = Pedido
    form_class = PedidoForm
    template_name = 'gestion/pedido_form.html'
    success_url = reverse_lazy('home')
    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)

# 3. VISTA DE REGISTRO
def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegistroForm()
    return render(request, 'registration/registro.html', {'form': form})

class ProyectoUpdateView(LoginRequiredMixin, UpdateView):
    model = Proyecto
    fields = ['nombre', 'descripcion']
    template_name = 'gestion/proyecto_form.html'
    success_url = reverse_lazy('home')

class ProyectoDeleteView(LoginRequiredMixin, DeleteView):
    model = Proyecto
    template_name = 'gestion/proyecto_confirm_delete.html'
    success_url = reverse_lazy('home')


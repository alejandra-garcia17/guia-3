# ============================================================
#   VISTAS BASADAS EN FUNCIONES (VBF)
# ============================================================
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from .models import Cargo, Empleado
from .forms import CargoForm, EmpleadoForm


# ---------- CARGOS - VBF ----------

def cargo_lista_vbf(request):
    cargos = Cargo.objects.all()
    return render(request, 'empleados/vbf/cargo_lista.html', {'cargos': cargos})


def cargo_crear_vbf(request):
    if request.method == 'POST':
        form = CargoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cargo registrado correctamente.')
            return redirect('cargo_lista_vbf')
    else:
        form = CargoForm()
    return render(request, 'empleados/vbf/cargo_form.html', {'form': form, 'titulo': 'Nuevo Cargo'})


def cargo_editar_vbf(request, pk):
    cargo = get_object_or_404(Cargo, pk=pk)
    if request.method == 'POST':
        form = CargoForm(request.POST, instance=cargo)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cargo actualizado correctamente.')
            return redirect('cargo_lista_vbf')
    else:
        form = CargoForm(instance=cargo)
    return render(request, 'empleados/vbf/cargo_form.html', {'form': form, 'titulo': 'Editar Cargo'})


def cargo_eliminar_vbf(request, pk):
    cargo = get_object_or_404(Cargo, pk=pk)
    if request.method == 'POST':
        cargo.delete()
        messages.success(request, 'Cargo eliminado correctamente.')
        return redirect('cargo_lista_vbf')
    return render(request, 'empleados/vbf/cargo_confirmar_eliminar.html', {'cargo': cargo})


# ---------- EMPLEADOS - VBF ----------

def empleado_lista_vbf(request):
    empleados = Empleado.objects.select_related('cargo').all()
    return render(request, 'empleados/vbf/empleado_lista.html', {'empleados': empleados})


def empleado_crear_vbf(request):
    if request.method == 'POST':
        form = EmpleadoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Empleado registrado correctamente.')
            return redirect('empleado_lista_vbf')
    else:
        form = EmpleadoForm()
    return render(request, 'empleados/vbf/empleado_form.html', {'form': form, 'titulo': 'Nuevo Empleado'})


def empleado_editar_vbf(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        form = EmpleadoForm(request.POST, instance=empleado)
        if form.is_valid():
            form.save()
            messages.success(request, 'Empleado actualizado correctamente.')
            return redirect('empleado_lista_vbf')
    else:
        form = EmpleadoForm(instance=empleado)
    return render(request, 'empleados/vbf/empleado_form.html', {'form': form, 'titulo': 'Editar Empleado'})


def empleado_eliminar_vbf(request, pk):
    empleado = get_object_or_404(Empleado, pk=pk)
    if request.method == 'POST':
        empleado.delete()
        messages.success(request, 'Empleado eliminado correctamente.')
        return redirect('empleado_lista_vbf')
    return render(request, 'empleados/vbf/empleado_confirmar_eliminar.html', {'empleado': empleado})


# ============================================================
#   VISTAS BASADAS EN CLASES (VBC)
# ============================================================

# ---------- CARGOS - VBC ----------

class CargoListaVBC(ListView):
    model = Cargo
    template_name = 'empleados/vbc/cargo_lista.html'
    context_object_name = 'cargos'


class CargoCrearVBC(CreateView):
    model = Cargo
    form_class = CargoForm
    template_name = 'empleados/vbc/cargo_form.html'
    success_url = reverse_lazy('cargo_lista_vbc')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = 'Nuevo Cargo'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Cargo registrado correctamente.')
        return super().form_valid(form)


class CargoEditarVBC(UpdateView):
    model = Cargo
    form_class = CargoForm
    template_name = 'empleados/vbc/cargo_form.html'
    success_url = reverse_lazy('cargo_lista_vbc')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = 'Editar Cargo'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Cargo actualizado correctamente.')
        return super().form_valid(form)


class CargoEliminarVBC(DeleteView):
    model = Cargo
    template_name = 'empleados/vbc/cargo_confirmar_eliminar.html'
    success_url = reverse_lazy('cargo_lista_vbc')
    context_object_name = 'cargo'

    def form_valid(self, form):
        messages.success(self.request, 'Cargo eliminado correctamente.')
        return super().form_valid(form)


# ---------- EMPLEADOS - VBC ----------

class EmpleadoListaVBC(ListView):
    model = Empleado
    template_name = 'empleados/vbc/empleado_lista.html'
    context_object_name = 'empleados'
    queryset = Empleado.objects.select_related('cargo').all()


class EmpleadoCrearVBC(CreateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'empleados/vbc/empleado_form.html'
    success_url = reverse_lazy('empleado_lista_vbc')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = 'Nuevo Empleado'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Empleado registrado correctamente.')
        return super().form_valid(form)


class EmpleadoEditarVBC(UpdateView):
    model = Empleado
    form_class = EmpleadoForm
    template_name = 'empleados/vbc/empleado_form.html'
    success_url = reverse_lazy('empleado_lista_vbc')

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['titulo'] = 'Editar Empleado'
        return ctx

    def form_valid(self, form):
        messages.success(self.request, 'Empleado actualizado correctamente.')
        return super().form_valid(form)


class EmpleadoEliminarVBC(DeleteView):
    model = Empleado
    template_name = 'empleados/vbc/empleado_confirmar_eliminar.html'
    success_url = reverse_lazy('empleado_lista_vbc')
    context_object_name = 'empleado'

    def form_valid(self, form):
        messages.success(self.request, 'Empleado eliminado correctamente.')
        return super().form_valid(form)

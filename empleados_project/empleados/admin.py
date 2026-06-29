from django.contrib import admin
from .models import Cargo, Empleado

@admin.register(Cargo)
class CargoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'descripcion']
    search_fields = ['nombre']

@admin.register(Empleado)
class EmpleadoAdmin(admin.ModelAdmin):
    list_display = ['apellidos', 'nombres', 'correo', 'cargo', 'sueldo', 'fecha_ingreso']
    list_filter = ['cargo']
    search_fields = ['nombres', 'apellidos', 'correo']

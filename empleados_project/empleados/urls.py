from django.urls import path
from . import views

urlpatterns = [
    # ============================
    # VBF - Cargos
    # ============================
    path('vbf/cargos/', views.cargo_lista_vbf, name='cargo_lista_vbf'),
    path('vbf/cargos/nuevo/', views.cargo_crear_vbf, name='cargo_crear_vbf'),
    path('vbf/cargos/editar/<int:pk>/', views.cargo_editar_vbf, name='cargo_editar_vbf'),
    path('vbf/cargos/eliminar/<int:pk>/', views.cargo_eliminar_vbf, name='cargo_eliminar_vbf'),

    # ============================
    # VBF - Empleados
    # ============================
    path('vbf/empleados/', views.empleado_lista_vbf, name='empleado_lista_vbf'),
    path('vbf/empleados/nuevo/', views.empleado_crear_vbf, name='empleado_crear_vbf'),
    path('vbf/empleados/editar/<int:pk>/', views.empleado_editar_vbf, name='empleado_editar_vbf'),
    path('vbf/empleados/eliminar/<int:pk>/', views.empleado_eliminar_vbf, name='empleado_eliminar_vbf'),

    # ============================
    # VBC - Cargos
    # ============================
    path('vbc/cargos/', views.CargoListaVBC.as_view(), name='cargo_lista_vbc'),
    path('vbc/cargos/nuevo/', views.CargoCrearVBC.as_view(), name='cargo_crear_vbc'),
    path('vbc/cargos/editar/<int:pk>/', views.CargoEditarVBC.as_view(), name='cargo_editar_vbc'),
    path('vbc/cargos/eliminar/<int:pk>/', views.CargoEliminarVBC.as_view(), name='cargo_eliminar_vbc'),

    # ============================
    # VBC - Empleados
    # ============================
    path('vbc/empleados/', views.EmpleadoListaVBC.as_view(), name='empleado_lista_vbc'),
    path('vbc/empleados/nuevo/', views.EmpleadoCrearVBC.as_view(), name='empleado_crear_vbc'),
    path('vbc/empleados/editar/<int:pk>/', views.EmpleadoEditarVBC.as_view(), name='empleado_editar_vbc'),
    path('vbc/empleados/eliminar/<int:pk>/', views.EmpleadoEliminarVBC.as_view(), name='empleado_eliminar_vbc'),
]

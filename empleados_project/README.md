# Guía 3 - CRUD Django: Empleados y Cargos

## Descripción
Proyecto Django con CRUD completo de **Cargos** y **Empleados**, implementado en:
- **VBF** – Vistas Basadas en Funciones
- **VBC** – Vistas Basadas en Clases

## Estructura del proyecto
```
empleados_project/
├── empleados_project/       # Configuración del proyecto
│   ├── settings.py
│   └── urls.py
├── empleados/               # Aplicación principal
│   ├── models.py            # Modelos: Cargo, Empleado
│   ├── forms.py             # Formularios con Bootstrap
│   ├── views.py             # VBF + VBC
│   ├── urls.py              # Todas las rutas
│   ├── admin.py
│   ├── migrations/
│   └── templates/empleados/
│       ├── base.html        # Template base con sidebar
│       ├── vbf/             # Templates para VBF
│       └── vbc/             # Templates para VBC
└── manage.py
```

## Instalación y ejecución

```bash
# 1. Crear entorno virtual
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows

# 2. Instalar Django
pip install django

# 3. Aplicar migraciones
python manage.py migrate

# 4. Crear superusuario (opcional)
python manage.py createsuperuser

# 5. Iniciar servidor
python manage.py runserver
```

## URLs principales

| Sección | VBF | VBC |
|---------|-----|-----|
| Cargos - Lista | `/vbf/cargos/` | `/vbc/cargos/` |
| Cargos - Nuevo | `/vbf/cargos/nuevo/` | `/vbc/cargos/nuevo/` |
| Empleados - Lista | `/vbf/empleados/` | `/vbc/empleados/` |
| Empleados - Nuevo | `/vbf/empleados/nuevo/` | `/vbc/empleados/nuevo/` |

## Modelos

### Cargo
| Campo | Tipo |
|-------|------|
| nombre | CharField (max 100) |
| descripcion | CharField (max 200, opcional) |

### Empleado
| Campo | Tipo |
|-------|------|
| nombres | CharField (max 100) |
| apellidos | CharField (max 100) |
| correo | EmailField |
| sueldo | DecimalField (10 dígitos, 2 decimales) |
| fecha_ingreso | DateField |
| cargo | ForeignKey → Cargo |

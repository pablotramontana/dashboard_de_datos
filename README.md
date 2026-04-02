# 📊 Dashboard de Datos - Gestión de Ventas

[![Django](https://img.shields.io/badge/Django-5.2.8-green.svg)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)](https://www.mysql.com/)

Un dashboard web moderno construido con Django para la gestión integral de clientes, productos y ventas. Ideal para demostraciones, pruebas de desarrollo y aprendizaje de aplicaciones web full-stack.

## 🌟 Características Principales

- **👥 Gestión de Clientes**: CRUD completo con información detallada (nombre, email, teléfono, dirección)
- **📦 Control de Productos**: Inventario con categorías, precios y stock en tiempo real
- **💰 Seguimiento de Ventas**: Registro de transacciones con historial completo y análisis
- **📈 Dashboard Interactivo**: Visualización de métricas clave y estadísticas de negocio
- **🔄 Datos de Prueba**: Generación automática de datos aleatorios con Faker para entornos de desarrollo
- **🛡️ Panel de Administración**: Interfaz Django Admin para gestión avanzada
- **📱 Responsive Design**: Plantillas HTML optimizadas para diferentes dispositivos

## 🛠️ Tecnologías Utilizadas

- **Backend**: Django 5.2.8
- **Base de Datos**: MySQL 8.0+
- **Lenguaje**: Python 3.9+
- **Generación de Datos**: Faker (datos en español)
- **Frontend**: HTML5, CSS3, Bootstrap (opcional)
- **ORM**: Django ORM

## 🚀 Instalación y Configuración

### Prerrequisitos

- Python 3.9 o superior
- MySQL Server instalado y configurado
- Git (opcional, para clonar el repositorio)

### Pasos de Instalación

1. **Clona el repositorio** (si aplica):

   ```bash
   git clone <url-del-repositorio>
   cd dashboard-de-datos
   ```

2. **Crea un entorno virtual**:

   ```bash
   python -m venv .venv
   # En Windows:
   .\.venv\Scripts\activate
   # En Linux/Mac:
   source .venv/bin/activate
   ```

3. **Instala las dependencias**:

   ```bash
   pip install django faker mysqlclient
   ```

4. **Configura la base de datos**:
   - Asegúrate de que MySQL esté ejecutándose
   - Crea una base de datos llamada `dashboard_datos`
   - Actualiza las credenciales en `dashboard_datos/settings.py` si es necesario

5. **Ejecuta las migraciones**:

   ```bash
   python manage.py migrate
   ```

6. **Genera datos de prueba** (opcional):
   ```bash
   python manage.py seed_data
   ```

## ▶️ Uso de la Aplicación

### Iniciar el Servidor de Desarrollo

```bash
python manage.py runserver
```

Accede a la aplicación en: `http://127.0.0.1:8000/`

### Panel de Administración

1. Crea un superusuario:

   ```bash
   python manage.py createsuperuser
   ```

2. Accede al admin en: `http://127.0.0.1:8000/admin/`

### Funcionalidades Disponibles

- **Dashboard Principal**: Vista general con estadísticas y métricas
- **Clientes**: Lista, creación, edición y eliminación de clientes
- **Productos**: Gestión completa del catálogo de productos
- **Ventas**: Registro y seguimiento de todas las transacciones

## 🔧 Generación de Datos Aleatorios

El comando `seed_data` utiliza la librería Faker para crear datos de prueba realistas:

- **50 Clientes**: Nombres, emails, teléfonos y direcciones en español
- **30 Productos**: Artículos con descripciones, precios aleatorios y categorías
- **200 Ventas**: Transacciones distribuidas en el último año

```bash
python manage.py seed_data
```

Los datos se generan aleatoriamente en cada ejecución, proporcionando un entorno de prueba dinámico.

## 📁 Estructura del Proyecto

```
dashboard-de-datos/
├── dashboard_datos/          # Configuración principal de Django
│   ├── settings.py          # Configuración (MySQL, apps instaladas)
│   ├── urls.py              # URLs principales
│   └── wsgi.py              # Configuración WSGI
├── clientes/                 # App de gestión de clientes
│   ├── models.py            # Modelo Cliente
│   ├── views.py             # Vistas CRUD
│   └── management/commands/seed_data.py  # Comando de datos
├── productos/                # App de productos
├── ventas/                   # App de ventas
├── dashboard/                # App del dashboard principal
├── templates/                # Plantillas HTML
├── static/                   # Archivos estáticos (CSS, JS, imágenes)
├── manage.py                 # Script de gestión de Django
└── README.md                 # Este archivo
```

## 🎯 Propósito y Uso

Este proyecto sirve como:

- **Plataforma de demostración** para mostrar capacidades de Django
- **Entorno de desarrollo** para practicar CRUD operations y relaciones de modelos
- **Base para proyectos reales** de gestión de ventas y clientes
- **Herramienta educativa** para aprender desarrollo web con Python

Perfecto para startups, pequeñas empresas o estudiantes que necesitan un sistema básico de gestión comercial.

## 🤝 Contribución

¡Las contribuciones son bienvenidas! Para contribuir:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

**Desarrollado con ❤️ usando Django**
**por Pablo Tramontana**

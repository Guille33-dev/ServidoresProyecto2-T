# 🎟️ Sistema de Gestión de Reservas de Eventos

Aplicación web desarrollada con **Django** que permite gestionar eventos, lugares y reservas. Los usuarios pueden registrarse, explorar eventos disponibles y hacer reservas. Los administradores pueden gestionar toda la plataforma desde un panel de control con estadísticas.

---

## 🚀 Cómo iniciar el proyecto en local

### 1. Clonar o descargar el proyecto

```bash
git clone <url-del-repositorio>
cd ProyectoAntigravity
```

### 2. Crear y activar un entorno virtual (recomendado)

```bash
# Crear el entorno virtual
python -m venv venv

# Activar en Windows
venv\Scripts\activate

# Activar en Linux/Mac
source venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install django
```

### 4. Aplicar las migraciones de base de datos

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear un superusuario (administrador)

Para acceder al panel de administración de Django y a las vistas restringidas, necesitas crear un perfil de administrador:

```bash
python manage.py createsuperuser
```

Se te pedirá que introduzcas:
- **Nombre de usuario**
- **Email** (opcional)
- **Contraseña** (mínimo 8 caracteres)

### 6. Iniciar el servidor de desarrollo

```bash
python manage.py runserver
```

La aplicación estará disponible en: **http://127.0.0.1:8000/**

---

## 🗺️ Rutas principales

| Ruta | Descripción | Acceso |
|------|-------------|--------|
| `/` | Lista de eventos (página principal) | Público |
| `/signup/` | Registro de nuevos usuarios | Público |
| `/login/` | Inicio de sesión | Público |
| `/logout/` | Cerrar sesión | Autenticado |
| `/venues/` | Lista de lugares | Público |
| `/events/` | Lista de eventos con filtros | Público |
| `/reservations/` | Lista de reservas del usuario | Autenticado |
| `/stats/` | Panel de estadísticas | Administrador |
| `/admin/` | Panel de administración de Django | Superusuario |

---

## 🔐 Panel de administración de Django

El panel de administración completo de Django está disponible en:

> **http://127.0.0.1:8000/admin/**

Para acceder necesitas el superusuario creado en el paso 5. Desde aquí podrás:

- Crear, editar y eliminar **Lugares**, **Eventos** y **Reservas** directamente
- Gestionar **usuarios** y sus **permisos**
- Ver todos los datos de la base de datos

---

## 👥 Roles y permisos

| Rol | Capacidades |
|-----|-------------|
| **Anónimo** | Ver eventos y lugares |
| **Usuario registrado** | Ver eventos, hacer y gestionar sus propias reservas |
| **Administrador** | Todo lo anterior + crear/editar/eliminar eventos y lugares, ver estadísticas, gestionar todas las reservas |

Para dar permisos de administrador a un usuario existente (sin ser superusuario), puedes hacerlo desde `/admin/` → Usuarios → seleccionar usuario → asignar permisos o grupos.

---

## 🧪 Ejecutar los tests

```bash
python manage.py test
```

El proyecto incluye tests para:
- **Modelos** (5 tests por modelo)
- **Formularios** (5 tests por formulario)
- **Vistas** (2 tests por vista: usuario anónimo y autenticado)

---

## 📊 Estadísticas

La vista de estadísticas en `/stats/` muestra:

- Total de lugares registrados
- Total de eventos
- Total de reservas
- Reservas confirmadas
- Plazas disponibles globales
- Gráfico de eventos por categoría
- Gráfico de reservas por estado

> ⚠️ Esta vista solo es accesible para usuarios con permisos de administrador.

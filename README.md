# 🎉 MoodParty

Proyecto universitario de desarrollado

**Integrantes:**
- Sergio Castro
- Andrés Marín
- Kumar Pérez

---

## ¿Qué es MoodParty?

MoodParty es una plataforma web que centraliza eventos sociales como fiestas, conciertos, festivales y bares. Los usuarios pueden descubrir eventos cercanos y unirse a grupos o "parches" para asistir acompañados.

---

## Tecnologías usadas

- **Python 3.10+**
- **Django 4.2** — framework backend
- **SQLite** — base de datos
- **HTML + Bootstrap 5** — frontend
- **Pillow** — manejo de imágenes

---

## ¿Cómo ejecutarlo?

### 1. Requisitos
Tener instalado Python 3.10 o superior.

### 2. Clonar el repositorio
```bash
git clone https://github.com/Sergio-CastroB/MoodParty.git
cd MoodParty
```

### 3. Crear y activar el entorno virtual
```bash
python -m venv venv
```
En Windows (PowerShell):
```bash
.\venv\Scripts\Activate.ps1
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 5. Aplicar migraciones
```bash
python manage.py makemigrations users
python manage.py makemigrations events
python manage.py makemigrations groups
python manage.py migrate
```

### 6. Cargar datos de prueba
```bash
python seed.py
```

### 7. Ejecutar el servidor
```bash
python manage.py runserver
```

Abre tu navegador en: http://127.0.0.1:8000

---

## Usuarios de prueba

| Usuario | Contraseña | Rol |
|---------|------------|-----|
| admin | admin1234 | Administrador |
| sergio | pass1234 | Organizador |
| andres | pass1234 | Organizador |
| kumar | pass1234 | Usuario |

El panel de administración está en: http://127.0.0.1:8000/admin

---

## Funcionalidades

- Registro e inicio de sesión de usuarios
- Publicación y visualización de eventos
- Filtro de eventos por categoría (fiesta, concierto, festival, bar)
- Creación de grupos "parches" para asistir a eventos
- Panel de administración



<img width="2320" height="960" alt="image" src="https://github.com/user-attachments/assets/edb9fd72-fce9-49b4-9ac7-4c5fc089c347" />

<img width="2400" height="1400" alt="image" src="https://github.com/user-attachments/assets/9c159472-4fd3-4649-9ca1-21cc2ff498cd" />



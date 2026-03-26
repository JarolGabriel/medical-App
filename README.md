# 🏥 DoctorApp - Sistema de Gestión Hospitalaria

API REST desarrollada con Django y Django REST Framework para la gestión integral de consultas médicas, citas, doctores y pacientes.

---

## 📋 Características Principales

- **Gestión de Doctores**: CRUD completo con control de disponibilidad y vacaciones
- **Gestión de Pacientes**: Registro de pacientes con historial médico
- **Sistema de Citas**: Creación, listado y eliminación de appointments
- **Departamentos Médicos**: Organización por especialidades
- **API RESTful**: Endpoints bien estructurados siguiendo estándares REST
- **Autenticación y Permisos**: Control de acceso basado en roles
- **Throttling**: Protección contra ataques DoS y abuso de la API
- **Serialización Anidada**: Respuestas detalladas con relaciones completas

---

## 🚀 Tecnologías Utilizadas

- **Python** 3.10+
- **Django** 4.x
- **Django REST Framework** (DRF)
- **SQLite** (Base de datos)
- **Git** (Control de versiones)

---

## 📦 Instalación

### 1. Clonar el repositorio
```bash
git clone [Ver repositorio en GitHub](https://github.com/JarolGabriel/medical-App)
cd doctorApp
```

### 2. Crear y activar entorno virtual
```bash
# En Linux/Mac
python3 -m venv venv
source venv/bin/activate

# En Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar la base de datos
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear superusuario (opcional)
```bash
python manage.py createsuperuser
```

### 6. Ejecutar el servidor
```bash
python manage.py runserver
```

La API estará disponible en: `http://127.0.0.1:8000/`

---

## 🔌 Endpoints Principales

### 🩺 Doctores

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/doctors/` | Listar todos los doctores |
| POST | `/api/doctors/` | Crear un nuevo doctor |
| GET | `/api/doctors/{id}/` | Obtener detalle de un doctor |
| PUT | `/api/doctors/{id}/` | Actualizar doctor completo |
| PATCH | `/api/doctors/{id}/` | Actualizar doctor parcial |
| DELETE | `/api/doctors/{id}/` | Eliminar un doctor |
| POST | `/api/doctors/{id}/set-on-vacation/` | Marcar doctor en vacaciones |
| POST | `/api/doctors/{id}/set-off-vacation/` | Quitar estado de vacaciones |
| GET | `/api/doctors/{id}/appointments/` | Listar citas del doctor |
| POST | `/api/doctors/{id}/appointments/` | Crear cita para el doctor |
| DELETE | `/api/doctors/{id}/appointments/?appointment_id={id}` | Eliminar cita específica |

### 👤 Pacientes

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/patients/` | Listar todos los pacientes |
| POST | `/api/patients/` | Crear un nuevo paciente |
| GET | `/api/patients/{id}/` | Obtener detalle de un paciente |
| PUT/PATCH | `/api/patients/{id}/` | Actualizar paciente |
| DELETE | `/api/patients/{id}/` | Eliminar un paciente |

### 📅 Citas (Appointments)

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/appointments/` | Listar todas las citas |
| POST | `/api/appointments/` | Crear una nueva cita |
| GET | `/api/appointments/{id}/` | Obtener detalle de una cita |
| PUT/PATCH | `/api/appointments/{id}/` | Actualizar cita |
| DELETE | `/api/appointments/{id}/` | Eliminar una cita |

### 🏢 Departamentos

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/api/departments/` | Listar todos los departamentos |
| POST | `/api/departments/` | Crear un nuevo departamento |
| GET | `/api/departments/{id}/` | Obtener detalle de un departamento |

---

## 📝 Ejemplos de Uso

### Crear un Doctor
```bash
POST /api/doctors/
Content-Type: application/json

{
  "first_name": "Juan",
  "last_name": "García",
  "qualification": "MD, Especialista en Cardiología",
  "contact_number": "123-456-789",
  "email": "juan.garcia@hospital.com",
  "address": "Calle Principal 123",
  "biography": "Doctor con 15 años de experiencia",
  "hire_date": "2020-05-05",
  "is_on_vacation": false,
  "department": 1
}
```

### Crear una Cita
```bash
POST /api/doctors/1/appointments/
Content-Type: application/json

{
  "patient": 1,
  "appointment_date": "2026-04-10",
  "appointment_time": "14:30:00",
  "notes": "Consulta de seguimiento",
  "status": "scheduled"
}
```

### Eliminar una Cita
```bash
DELETE /api/doctors/1/appointments/?appointment_id=2
```

### Respuesta Exitosa (Cita Creada)
```json
{
  "id": 3,
  "patient": 1,
  "doctor": 1,
  "appointment_date": "2026-04-10",
  "appointment_time": "14:30:00",
  "notes": "Consulta de seguimiento",
  "status": "scheduled",
  "doctor_details": {
    "id": 1,
    "full_name": "Dr. Juan García",
    "qualification": "MD, Especialista en Cardiología",
    "department_details": {
      "id": 1,
      "name": "Cardiología"
    }
  },
  "patient_details": {
    "id": 1,
    "first_name": "María",
    "last_name": "González",
    "age": 35
  }
}
```

---

## 🔐 Autenticación y Permisos

El proyecto implementa un sistema de permisos personalizado:

- **IsAuthenticated**: Permite lectura a todos, escritura solo a usuarios autenticados
- **IsDoctor**: Permiso personalizado que verifica si el usuario es un doctor

### Permisos por Endpoint
- **Lectura (GET)**: Disponible para todos
- **Escritura (POST, PUT, PATCH, DELETE)**: Solo usuarios autenticados con permisos de doctor

---

## ⚡ Throttling (Límites de Peticiones)

Para prevenir abuso y ataques DoS, se implementan los siguientes límites:

### Límites Globales
- **Usuarios Anónimos**: 50 peticiones por día
- **Usuarios Autenticados**: 500 peticiones por día

### Límites por Endpoint
- **Appointments**: 20 peticiones por hora
- **Set Vacation Status**: 10 peticiones por día
- **Delete Appointment**: 5 peticiones por hora

### Respuesta al Exceder el Límite
```json
{
  "detail": "Request was throttled. Expected available in 3600 seconds."
}
```
**Status Code**: `429 Too Many Requests`

---

## 🧪 Testing

Ejecutar todos los tests:
```bash
python manage.py test
```

Ejecutar tests de un módulo específico:
```bash
python manage.py test doctors
python manage.py test patients
```

Ejecutar un test específico:
```bash
python manage.py test doctors.tests.DoctorViewSetTests.test_list_should_return_200
```

---

## 📁 Estructura del Proyecto

```
doctorApp/
├── doctors/              # App de doctores
│   ├── models.py         # Modelo Doctor, Department, Availability
│   ├── serializers.py    # Serializers con relaciones anidadas
│   ├── views.py          # ViewSets y custom actions
│   ├── permissions.py    # IsDoctor permission
│   └── tests.py          # Tests unitarios
├── patients/             # App de pacientes
│   ├── models.py         # Modelo Patient, Insurance, MedicalRecord
│   ├── serializers.py
│   ├── views.py
│   └── tests.py
├── appointments/         # App de citas
│   ├── models.py         # Modelo Appointment, MedicalNote
│   ├── serializers.py
│   ├── views.py
│   └── tests.py
├── doctorApp/            # Configuración del proyecto
│   ├── settings.py       # Configuración de Django y DRF
│   ├── urls.py           # Rutas principales
│   └── wsgi.py
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🔧 Configuración Avanzada

### Variables de Entorno (Producción)
```bash
# .env
SECRET_KEY=tu_secret_key_aqui
DEBUG=False
ALLOWED_HOSTS=tudominio.com,www.tudominio.com
DATABASE_URL=postgresql://user:pass@host:5432/dbname
```

### Configuración de CORS (si usas frontend separado)
```bash
pip install django-cors-headers
```

Agregar en `settings.py`:
```python
INSTALLED_APPS = [
    'corsheaders',
    # ...
]

MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',
    # ...
]

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",  # React, Vue, etc.
]
```

---

## 🐛 Troubleshooting

### Error: "No module named 'rest_framework'"
```bash
pip install djangorestframework
```

### Error: "Table doesn't exist"
```bash
python manage.py makemigrations
python manage.py migrate
```

### Error: "CSRF verification failed"
Si estás en desarrollo, puedes desactivarlo temporalmente en `settings.py`:
```python
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.SessionAuthentication',
    ],
}
```

---

## 📚 Recursos de Aprendizaje

- [Documentación Django](https://docs.djangoproject.com/)
- [Documentación Django REST Framework](https://www.django-rest-framework.org/)
- [Tutorial DRF en Español](https://www.django-rest-framework.org/tutorial/quickstart/)

---

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz un Fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/NuevaCaracteristica`)
3. Haz commit de tus cambios (`git commit -m 'Agregar nueva característica'`)
4. Push a la rama (`git push origin feature/NuevaCaracteristica`)
5. Abre un Pull Request

---

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

---

## ✍️ Autor

**Jarol Gabriel**
- GitHub: [@JarolGabriel](https://github.com/JarolGabriel)
- Proyecto de aprendizaje: Full-Stack & AI Engineer

---

## 🎯 Próximas Características

- [ ] Autenticación con JWT (JSON Web Tokens)
- [ ] Sistema de notificaciones por email
- [ ] Dashboard administrativo
- [ ] Exportación de reportes (PDF/Excel)
- [ ] Integración con calendario (Google Calendar)
- [ ] Sistema de recordatorios automáticos
- [ ] Historial médico detallado con archivos adjuntos
- [ ] API de estadísticas y métricas
- [ ] Deployment a producción (Railway/Heroku)

---

**⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub!**

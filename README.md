# Sistema de Gestión Vehicular - Documentación de Evaluaciones Sumativas

# Evaluación Sumativa 1 - Ponderación 15% (Unidad 1: Tecnologías del lado del servidor)
# Viernes 4 de septiembre de 2026 [04-09-2026]

# Evaluación Sumativa 2 - Ponderación 25% (Unidad 2: Framework backend)  
# Viernes 23 de octubre de 2026 [23-10-2026]

# Evaluación Sumativa 3 - Ponderación 30% (Unidad 3: API restful con integración a base de datos)
# Viernes 27 de noviembre de 2026 [27-11-2026]

# Evaluación Sumativa 4 - Ponderación 30% (Unidad 3: API restful con integración a base de datos)
# Viernes 11 de diciembre de 2026 [11-12-2026]

Este repositorio contiene el desarrollo acumulativo del Proyecto Back End para el **Sistema de Control de Vehículos y Mantenciones**, correspondiente al proceso formativo de la asignatura práctica **Programación Back End**.

Aquí 

---

## 📑 Tabla de Contenidos
1. [Resumen General del Proyecto](#1-resumen-general-del-proyecto)
2. [Estructura del Proyecto](#2-estructura-del-proyecto)
3. [Unidad 1: Tecnologías del lado del servidor (Evaluación 1)](#3-unidad-1-tecnologías-del-lado-del-servidor-evaluación-1)
    * [Aprendizajes Esperados y Criterios de Evaluación](#aprendizajes-esperados---unidad-1)
    * [Contenidos Abordados](#contenidos-abordados---unidad-1)
    * [Desarrollo de la Actividad (ABP / PLT)](#desarrollo-de-la-actividad---unidad-1)
4. [Unidad 2: Framework back end (Evaluación 2)](#4-unidad-2-framework-back-end-evaluación-2)
    * [Aprendizajes Esperados y Criterios de Evaluación](#aprendizajes-esperados---unidad-2)
    * [Contenidos Abordados](#contenidos-abordados---unidad-2)
    * [Desarrollo de la Actividad (ABP / PLT)](#desarrollo-de-la-actividad---unidad-2)
5. [Unidad 3: CRUD Web con CBV y Complemento API REST (Evaluación 3)](#5-unidad-3-crud-web-con-cbv-y-complemento-api-rest-evaluación-3)
    * [Objetivo y Alcance](#objetivo-y-alcance---unidad-3)
    * [Aspectos Clave Implementados](#aspectos-clave-implementados---unidad-3)
6. [Unidad 3: Seguridad, Autenticación, Permisos y Documentación de APIs (Evaluación 4)](#6-unidad-3-seguridad-autenticación-permisos-y-documentación-de-apis-evaluación-4)
    * [Antecedentes y Objetivo General](#antecedentes-y-objetivo-general---evaluación-4)
    * [Requerimientos Acumulativos y Nuevos Requerimientos](#requerimientos-acumulativos-y-nuevos-requerimientos---evaluación-4)
    * [Autenticación, Sesiones, Grupos y Control de Acceso](#autenticación-sesiones-grupos-y-control-de-acceso)
    * [Documentación OpenAPI con drf-yasg (Swagger y ReDoc)](#documentación-openapi-con-drf-yasg-swagger-y-redoc)
    * [Seguridad de Credenciales, Variables de Entorno y Entregables](#seguridad-de-credenciales-variables-de-entorno-y-entregables)
7. [Uso e Integración de Inteligencia Artificial (IA)](#7-uso-e-integración-de-inteligencia-artificial-ia)
8. [Instrucciones de Instalación y Despliegue Local](#8-instrucciones-de-instalación-y-despliegue-local)
9. [Endpoints y Rutas Principales del Sistema](#9-endpoints-y-rutas-principales-del-sistema)
10. [Autor e Información Académica](#10-autor-e-información-académica)

---

## 1. Resumen General del Proyecto
El proyecto consiste en una aplicación web desarrollada con **Django** y **Django REST Framework (DRF)** orientada a la resolución de problemáticas frecuentes en la gestión vehicular, control de flota, auditoría operativa y seguimiento de mantenciones en talleres.

A lo largo del proceso formativo y sumativo, la solución evolucionó de manera acumulativa:
* **Evaluación Sumativa 1 — Ponderación 15% (Unidad 1):** Prototipo inicial bajo arquitectura MVC/MVT con consumo de datos estáticos en formato JSON.
* **Evaluación Sumativa 2 — Ponderación 25% (Unidad 2):** Integración con base de datos relacional (**MySQL**), ORM de Django, panel administrativo (`Django Admin`), configuración mediante variables de entorno `.env` y endpoints API REST.
* **Evaluación Sumativa 3 — Ponderación 30% (Unidad 3):** CRUD web completo mediante Vistas Basadas en Clases (CBV) nativas (`ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`) y formularios `ModelForm` con widgets HTML personalizados sobre los modelos del dominio.
* **Evaluación Sumativa 4 — Ponderación 30% (Unidad 3):** Incorporación de autenticación y gestión de sesiones, registro/login/logout, protección de vistas mediante `LoginRequiredMixin` y `PermissionRequiredMixin`, administración de grupos y permisos (`auth.Group`), manejo de acceso denegado (`403.html`), desacoplamiento seguro de credenciales y `SECRET_KEY`, y documentación automática de APIs con **`drf-yasg`** (**Swagger** y **ReDoc**).

---

## 2. Estructura del Proyecto

```text
Back-End-Vehiculos-IEI-N4-C3-/
│
├── drf/                        # Configuración principal del proyecto Django
    ├── asgi.py                 # es el punto de entrada ASGI (Asynchronous Server Gateway Interface) que Django genera 
    ├                             dentro de la carpeta de configuración de tu proyecto (drf/).
│   ├
│   ├── settings.py             # Configuración de BD MySQL, apps, .env, sesiones, DRF, JWT y drf-yasg
│   ├── urls.py                 # Enrutador principal (admin, index, vehiculos/, auth, JWT, Swagger y ReDoc)
│   └── wsgi.py                 # Interfaz WSGI para servidores web
│
│
├── vehiculos/                  # Aplicación principal de gestión vehicular
│   ├── fixtures/               # Datos de prueba en formato JSON (01 a 06)
│   ├── migrations/             # Migraciones actualizadas del ORM
│   ├── static/                 # Archivos estáticos locales (Bootstrap, Bootswatch, jQuery, DataTables, logos)
│   ├── templates/              # Plantillas HTML (base.html, index.html, 403.html, auth y CRUD CBV)
        ├── auth/               # Corresponde a recuperar la contraseña olvidada y hacer una nueva
│   │   ├── grupos/             # Vistas web para gestión de grupos y permisos
│   │   ├── registration/       # Plantillas de autenticación y registro de usuarios
        ├── vehiculos/          # Plantillas Hijas de HTML de los 19 Modelos De Datos
        ├── 403.html            # Error HTTP 403 personalizado por permisos insuficientes
        ├── 404.html            # Error HTTP 404 personalizado para rutas no encontradas
        ├── base.html           # Plantilla maestra con Bootstrap 5, barra de navegación y pie de página
        └── index.html          # Vista pública de bienvenida y acceso principal al sistema
│   ├── admin.py                # Registro y personalización de modelos en Django Admin
│   ├── apps.py                 # Configuración del módulo vehiculos
│   ├── forms.py                # Formularios ModelForm y formularios de grupos/registro con widgets HTML
│   ├── models.py               # Modelos relacionales de datos (ORM) y extensión de usuario
│   ├── serializer.py           # Serializadores DRF para exposición de endpoints REST
│   ├── urls.py                 # Registro de rutas web (CBV y gestión de grupos) bajo /vehiculos/
│   └── views.py                # Vistas basadas en clases (CBV) protegidas por autenticación y permisos
│
├── .env                        # Variables de entorno locales para BD y seguridad (excluido por .gitignore)
├── .gitignore                  # Reglas de exclusión para entorno virtual, secretos y archivos temporales
├── asignar_permisos.sql        # Script SQL: Asignación de permisos al usuario de aplicación
├── iei_n4_c3.sql               # Script SQL: Creación de la base de datos
├── iei-n4-c3.sql               # Script SQL: Creación del usario de aplicacion
├── manage.py                   # Script de gestión principal de Django
├── requirements.txt            # Dependencias del entorno virtual generadas con pip freeze
└── README.md                   # Documentación técnica acumulativa del repositorio
```

---

## 3. Unidad 1: Tecnologías del lado del servidor (Evaluación 1)

### Aprendizajes Esperados - Unidad 1
* **1.1** Utiliza tecnologías del lado del servidor para resolver problemáticas planteadas, de acuerdo con la sintaxis del lenguaje y el uso de herramientas de inteligencia artificial como apoyo para mejorar la eficiencia del desarrollo.

### Criterios de Evaluación - Unidad 1
* **1.1.1** Identifica variables y operaciones del lenguaje, según requerimiento.
* **1.1.2** Codifica instrucciones, estructuras y operadores, según requerimientos.
* **1.1.3** Codifica instrucciones utilizando paquetes externos, según requerimientos.
* **1.1.4** Implementa una aplicación sencilla en Django, según los requerimientos establecidos y las recomendaciones generadas por herramientas de inteligencia artificial.

### Contenidos Abordados - Unidad 1
* Tecnologías del lado del servidor, protocolos (HTTP/HTTPS), servicios de hosting y dominios.
* Patrón de arquitectura **Modelo-Vista-Controlador (MVC)** / **Modelo-Vista-Template (MVT)**.
* Django Framework: Instalación, entorno virtual y estructura básica de proyectos.
* Implementación inicial de Vistas (`views.py`), Plantillas (`templates/`) y Modelos (`models.py`).
* Integración de herramientas de Inteligencia Artificial como apoyo al diseño de interfaces de usuario y generación de datos de prueba en formato JSON.

### Desarrollo de la Actividad - Unidad 1
* **Estrategia Didáctica:** Aprendizaje Basado en Problemas (ABP) y Prácticas de Laboratorio/Taller (PLT).
* **Entregable:** Construcción de un sitio inicial en Django sin conexión inicial a base de datos relacional. Los datos de prueba (vehículos, talleres, estados) se cargaron mediante estructuras en formato **JSON** procesadas desde las vistas para renderizarse en las plantillas HTML.

---

## 4. Unidad 2: Framework backend (Evaluación 2)

### Aprendizajes Esperados - Unidad 2
* **2.1** Codifica aplicaciones web para proponer soluciones tentativas a una problemática, utilizando un framework del lado del servidor y herramientas de inteligencia artificial como apoyo al desarrollo.

### Criterios de Evaluación - Unidad 2
* **2.1.1** Configura la conexión a una base de datos, según requerimiento.
* **2.1.2** Utiliza el administrador de Django (`Django Admin`), de acuerdo a los requerimientos.
* **2.1.3** Codifica funciones que realicen operaciones CRUD (Create, Read, Update, Delete) sobre una base de datos, según requerimiento.
* **2.1.4** Codifica una aplicación back-end con acceso a base de datos y seguridad, según los requerimientos del problema planteado y orientaciones generadas por herramientas de inteligencia artificial.

### Contenidos Abordados - Unidad 2
* Conexión y configuración de motores de Base de Datos relacionales (**MySQL**) mediante `settings.py` y variables de entorno `.env`.
* **Django ORM (Object-Relational Mapping):** Creación y ejecución de migraciones (`makemigrations` y `migrate`).
* Panel de administración avanzado **Django Admin** (`admin.py`) para la gestión administrativa de registros.
* Implementación de operaciones **CRUD** completas a través de vistas y Django REST Framework (`serializer.py` y ViewSets).
* Estructuración del código back-end asistida por herramientas de Inteligencia Artificial para optimización y legibilidad.

### Desarrollo de la Actividad - Unidad 2
* **Estrategia Didáctica:** Aprendizaje Basado en Problemas (ABP) y Prácticas de Laboratorio/Taller (PLT).
* **Entregable:** Aplicación web back-end completa con persistencia de datos relacional en MySQL, scripts SQL de creación de base de datos, usuario y permisos, migraciones aplicadas y endpoints API REST operativos.

---

## 5. Unidad 3: CRUD Web con CBV y Complemento API REST (Evaluación 3)

### Objetivo y Alcance - Unidad 3
Complementar el proyecto acumulativo en Django y Django REST Framework mediante un CRUD web completo utilizando Vistas Basadas en Clases (CBV) nativas (`ListView`, `DetailView`, `CreateView`, `UpdateView` y `DeleteView` con confirmación previa), formularios centralizados en `forms.py` con `ModelForm` y widgets HTML personalizados, navegación funcional y vista pública de bienvenida.

### Aspectos Clave Implementados - Unidad 3
* **CRUD Web con CBV y URLs:** Implementación de `ListView`, `DetailView`, `CreateView`, `UpdateView` y `DeleteView` para las entidades del modelo de datos registradas en `urls.py`.
* **Formularios (`forms.py`):** Definición explícita de campos mediante `ModelForm`, separación de responsabilidades respecto a vistas y modelos, y personalización de widgets HTML (`TextInput`, `NumberInput`, `EmailInput`, `PasswordInput`, `DateInput`, `Select`, `Textarea`, `CheckboxInput`, etc.) con clases y atributos de estilo.
* **Navegación, Interfaz y Vista Pública:** Menús/botones de navegación integrados en `base.html`, página de bienvenida pública y carga de datos de prueba mediante fixtures JSON (`01` a `06`).

---

## 6. Unidad 3: Seguridad, Autenticación, Permisos y Documentación de APIs (Evaluación 4)

### Antecedentes y Objetivo General - Evaluación 4
Evaluación acumulativa de la **Unidad 3** (**Ponderación 35%**) enfocada en incorporar mecanismos de autenticación, autorización basada en permisos y documentación automática de APIs utilizando **`drf-yasg`** sobre el proyecto desarrollado durante el semestre, manteniendo operativos el modelo de datos, migraciones, API REST, CRUD web, variables de entorno, scripts SQL y repositorio GitHub.

### Requerimientos Acumulativos y Nuevos Requerimientos - Evaluación 4
* **Requerimientos Acumulativos Mantenidos:**
  * Proyecto Django funcional, modelo de datos completo y migraciones actualizadas.
  * CRUD web funcional y API REST operativa.
  * Repositorio GitHub actualizado, variables de entorno mediante `.env` y scripts SQL de base de datos, usuario y permisos.
* **Nuevos Requerimientos Implementados:**
  * Login, registro y logout funcionales mediante sesiones de Django.
  * Protección de vistas utilizando `LoginRequiredMixin` o equivalentes.
  * Control de permisos mediante `PermissionRequiredMixin` o `permission_required`.
  * Implementación y administración de grupos y permisos (`auth.Group`) con restricción de acceso según permisos asignados.
  * Documentación **Swagger** y **ReDoc** generada automáticamente mediante **`drf-yasg`**.
  * Configuración segura de credenciales y `SECRET_KEY`.

### Autenticación, Sesiones, Grupos y Control de Acceso
* **Sesiones, Login, Logout y Registro:** El sistema gestiona sesiones de usuario en Django con vistas de inicio de sesión (`/login/`), cierre de sesión (`/logout/` mediante `POST` con protección CSRF) y registro (`/registro/`), reflejando el estado de sesión en la barra de navegación.
* **Restricción por Autenticación y Permisos:** Las vistas internas exigen sesión iniciada (`LoginRequiredMixin`) y validan los permisos correspondientes del modelo (`PermissionRequiredMixin`). Cuando un usuario autenticado carece de los permisos requeridos, el sistema responde con código **403 (Acceso denegado)** renderizando `403.html` con el diseño de `base.html`.
* **Grupos y Usuarios en Grupos:** Los roles y conjuntos de permisos se administran mediante grupos de Django (por ejemplo, el grupo **Jefe Superior**), vinculando usuarios a dichos grupos para habilitar o restringir acciones CRUD y de administración según los permisos asignados.

### Documentación OpenAPI con `drf-yasg` (Swagger y ReDoc)
* Se integró **`drf-yasg`** para generar automáticamente la especificación OpenAPI de los endpoints REST del proyecto:
  * **Swagger UI (`/swagger/`):** Interfaz interactiva para inspeccionar endpoints, parámetros, esquemas y probar solicitudes HTTP.
  * **ReDoc (`/redoc/`):** Vista de documentación estructurada y legible de la API REST.
  * **Especificación OpenAPI (`/swagger.json` y `/swagger.yaml`):** Esquema formal exportable de los servicios expuestos.

### Seguridad de Credenciales, Variables de Entorno y Entregables
* **`SECRET_KEY` y Credenciales de BD:** Desacopladas del código fuente mediante variables de entorno en `.env` (cargadas en `settings.py`), evitando exponer secretos o contraseñas de base de datos en el repositorio.
* **`.env.example` y `.gitignore`:** Se incluye `.env.example` como referencia de configuración y `.gitignore` configurado para excluir `.env`, entornos virtuales y archivos temporales.
* **Entregables y Evidencias Obligatorias:**
  * URL del repositorio GitHub actualizada.
  * `README.md` y `requirements.txt` (`pip freeze`) actualizados.
  * Archivo `.env.example` y scripts SQL de base de datos, usuario y permisos.
  * Archivo PDF de evidencias con capturas que muestran la **URL visible en el navegador** y el **registro de consola o servidor visible** para: login exitoso, logout exitoso, acceso a recursos protegidos, acceso denegado (403), administración de grupos y permisos, Swagger operativo y ReDoc operativo.

---

## 7. Uso e Integración de Inteligencia Artificial (IA)

En cumplimiento con los requerimientos académicos del curso a lo largo de las **Unidades 1, 2 y 3**, el desarrollo del proyecto contó principalmente con el apoyo técnico de **Google Gemini**, complementado puntualmente por **ChatGPT** en la etapa inicial:

* **Google Gemini (Unidades 1, 2 y 3):**
  1. **Diseño de Interfaz y Plantillas:** Generación y refactorización de estructuras HTML5 integradas en `base.html`, `index.html`, vistas de error (`403.html` y `404.html`), formularios de gestión de grupos (`crear_formulario_grupo.html` y `editar_grupo.html`) y flujo de autenticación con estilos Bootstrap 5.
  2. **Generación de Datos de Prueba (Fixtures):** Creación y depuración de conjuntos de datos en formato JSON (`01` a `06`) para poblar los 19 modelos relacionales en MySQL respetando la integridad referencial.
  3. **Estructuración de Código, Seguridad y API:** Apoyo en la implementación y revisión de modelos, formularios `ModelForm`, vistas basadas en clases (CBV), protección mediante `LoginRequiredMixin` y `PermissionRequiredMixin`, administración de grupos/permisos y documentación OpenAPI con `drf-yasg` (Swagger y ReDoc).
  4. **Documentación Técnica:** Organización, síntesis y redacción profesional de este archivo `README.md` acumulativo.
* **ChatGPT (Unidad 1):** Utilizado específicamente durante la etapa inicial para la generación de imágenes de íconos visuales incorporados en la interfaz del sistema.

---

## 8. Instrucciones de Instalación y Despliegue Local

Para ejecutar el proyecto localmente, siga los pasos descritos a continuación:

### 1. Clonar el repositorio
```bash
git clone https://github.com/Lientur03/Back-End-Vehiculos-IEI-N4-C3-
cd Back-End-Vehiculos-IEI-N4-C3-
```

### 2. Crear y activar entorno virtual
```bash
python -m venv ambiente

# En Windows (PowerShell):
.\ambiente\Scripts\Activate

# En Linux/macOS:
source ambiente/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno y Base de Datos
1. Copie `.env.example` a `.env` y complete `SECRET_KEY`, `DEBUG` y las credenciales de conexión a MySQL (`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`).
2. Ejecute los scripts SQL de creación de base de datos, usuario y permisos incluidos en el proyecto.
3. Aplique las migraciones del ORM:
```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Crear superusuario y cargar datos de prueba (Fixtures)
```bash
python manage.py createsuperuser
python manage.py loaddata 01_estados_reglas.json 02_clientes_vehiculos.json 03_personal_y_perfiles.json 04_gestion_operacion_datos.json 05_consultas_reportes_indicadores.json 06_actividad_publica_privada.json
```

### 6. Iniciar el servidor de desarrollo
```bash
python manage.py runserver
```
El proyecto estará disponible en `http://127.0.0.1:8000/`.

---

## 9. Endpoints y Rutas Principales del Sistema

### Vistas Web, Autenticación y Grupos
* `/` y `/vehiculos/index/` — Vista pública de bienvenida de la aplicación y acceso al sistema.
* `/login/` — Inicio de sesión mediante sesiones de Django.
* `/logout/` — Cierre de sesión.
* `/registro/` — Registro de nuevos usuarios en la plataforma.
* `/vehiculos/` — Módulos CRUD web mediante Vistas Basadas en Clases (`ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`) protegidos por autenticación y permisos.
* `/vehiculos/grupos/listar/` — Administración de grupos y permisos (listar, crear, detalle, editar y eliminar).
* `/admin/` — Panel administrativo de Django para gestión interna de la base de datos.

### API REST y Documentación OpenAPI (`drf-yasg`)
* `/swagger/` — Documentación interactiva Swagger UI generada con `drf-yasg`.
* `/redoc/` — Documentación técnica ReDoc generada con `drf-yasg`.
* `/swagger.json` y `/swagger.yaml` — Especificación OpenAPI exportable.
* `/api-auth/` — Autenticación de sesión para pruebas en la API navegable de DRF.
* `/api/token/` y `/api/token/refresh/` — Endpoints de autenticación mediante tokens JWT.

---

## 10. Autor e Información Académica
* **Estudiante:** Andrés Lientur Hormazábal Fuentes
* **Institución:** INACAP Sede Temuco - Instituto Profesional (IP)
* **Carrera:** Ingeniería en Informática
* **Asignatura:** Programación Back End
* **Docente:** Erick Bailey Rebolledo
* **Sección:** IEI-N4-C3
# Proyecto CRUD Django

Este proyecto es una aplicación CRUD desarrollada con Django, creada con el objetivo de practicar y mejorar mis habilidades en el desarrollo web con este framework.

## Instalación y configuración en entorno local

Sigue estos pasos para instalar y ejecutar el proyecto en tu entorno local:

### 1. Clona el repositorio

```sh
git clone https://github.com/BrandoAp/django-basic-practice.git
cd django-basic-practice
```

### 2. Crea y activa un entorno virtual

Si no tienes un entorno virtual, puedes crearlo y activarlo con:

```sh
python -m venv environment
source environment/Scripts/activate  # En Windows
source environment/bin/activate      # En Linux/Mac
```

### 3. Instala las dependencias

Instala las dependencias necesarias usando `pip`:

```sh
pip install -r requirements.txt
```

### 4. Aplica las migraciones

Ejecuta las migraciones para preparar la base de datos:

```sh
python manage.py migrate
```

### 5. Ejecuta el servidor de desarrollo

Inicia el servidor local de Django:

```sh
python manage.py runserver
```

Accede a la aplicación en [http://localhost:8000](http://localhost:8000).

---

Este proyecto es únicamente para fines de práctica y aprendizaje con Django.

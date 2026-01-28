# Proyecto Django – Registro de Usuarios

Este proyecto consiste en una aplicación web desarrollada con Django que permite registrar usuarios y almacenarlos en una base de datos PostgreSQL. Fue realizado como actividad académica para evidenciar el uso de Django, PostgreSQL y GitHub.

---

## 1. Requisitos previos

Antes de ejecutar el proyecto es necesario tener instalado:

- Python 3.10 o superior  
- PostgreSQL  
- Git  
- Navegador web  

---

## 2. Clonar el repositorio

```bash
git clone https://github.com/JBaronOsorio/User-Register-AQTSFT.git
cd REPOSITORIO

---

## 3. Crear y activar el entorno virtual

```bash
python -m venv venv
venv\Scripts\activate

---

## 4. Instalar dependencias

```bash
pip install django psycopg2-binary

---

## 5. Configuración base de Datos

```sql
CREATE DATABASE usuarios_db;
CREATE USER usuario_django WITH PASSWORD 'password';
GRANT ALL PRIVILEGES ON DATABASE usuarios_db TO usuario_django;

---

## 6. Configuracion Settings.py y Migraciones

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'usuarios_db',
        'USER': 'usuario_django',
        'PASSWORD': 'password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

```bash
python manage.py makemigrations
python manage.py migrate

---

## 7. Ejecutar Servidor y probar app

```bash
python manage.py runserver

---





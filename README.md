# practica_crud_flask
* **Apellidos:** Quelca Mamani
* **Nombres:** Valeria Ruth
* **Paralelo:** B
* **CI:** 9993449
* **Fecha:** 30/11/2026

# Práctica API REST con Autenticación JWT y Control de Roles

API REST desarrollada con **Flask**, **MySQL** y **Flask-JWT-Extended** para la gestión de estudiantes con autenticación mediante tokens JWT con expiración de 30 minutos y autorización basada en roles (admin y editor).

## Usuarios de prueba registrados
* Administrador: 'username': 'admin1' | 'password': '1234' | 'rol': 'admin'
* Editor: 'username': 'editor1' | 'password': '1234' | 'rol': 'editor'

## Pasos de ejecución
1. Clonar el repositorio y entrar a la carpeta del proyecto.
2. Importar el archivo `academico.sql` en phpMyAdmin / MySQL.
3. Crear y activar el entorno virtual:
   python -m venv venv
   venv\Scripts\activate
4. Instalar las dependencias:
   pip install -r requirements.txt
5. Crear un archivo '.env' en la raíz con las siguientes variables:
   DB_HOST=localhost
   DB_USER=root
   DB_PASSWORD=
   DB_NAME=academico
   JWT_SECRET=clave_super_secreta_api_2026
6. (Opcional) Crear nuevos usuarios mediante consola:
   python crear_usuario.py
7. Ejecutar la aplicación:
   python app.py
   La API estará disponible en `http://127.0.0.1:5000`.

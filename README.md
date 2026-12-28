# Login de usuarios

Login de usuarios con Python, Tkinter y SQLite.

Aplicación de escritorio con una ventana de inicio de sesión que valida el email y la contraseña contra una base de datos SQLite.

<img width="263" height="335" alt="image" src="https://github.com/user-attachments/assets/20e96cd8-6c80-40d1-af26-6d9baa75802f" />

## Funciones

- Iniciar sesión con email y contraseña
- Agregar un usuario nuevo con nombre, edad, email y contraseña
- Ver los usuarios registrados en una tabla, con clave de administrador
- Consultar los usuarios desde la consola y buscarlos por email

## Tecnologías

- Python
- Tkinter
- SQLite

## Archivos

- `login.py`: ventana principal del login
- `consultas.py`: consultas a la base de datos desde la consola

## Cómo ejecutarlo

1. Tener Python instalado
2. Ejecutar el archivo principal: `python login.py`

La aplicación usa una base de datos llamada `example.db` con una tabla `users` con las columnas id, nombre, edad, email y password.
Login de usuarios con Python, Tkinter y SQLite

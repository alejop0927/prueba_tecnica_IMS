## Para la instalacion de la app:

| # | Qué significa                     | Comando                                 | ¿Se debe ejecutar?                 |
| - | --------------------------------- | --------------------------------------- | ---------------------------------- |
| 0 | Crear el proyecto Django          | `django-admin startproject mi_proyecto` | No, ya se creó el proyecto         |
| 1 | Cambiar a la carpeta del proyecto | `cd mi_proyecto`                        | Sí                                 |
| 2 | Instalar Django                   | `pip install django`                    | Sí, necesario si no está instalado |
| 3 | Crear la app dentro del proyecto  | `python manage.py startapp mi_app`      | No, ya existe la app               |
| 4 | instalar dependencia mysql        | `pip install mysqlclient`               | Sí                                 |
| 5 | Crear las migraciones iniciales   | `python manage.py makemigrations`  | Sí, para generar los archivos de migración según tus modelos  |
| 6 | Aplicar las migraciones a la base | `python manage.py migrate`         | Sí, para que Django cree las tablas en la BD                  |
| 7 | Correr el servidor de desarrollo  | `python manage.py runserver`       | Sí, para probar la app localmente en `http://127.0.0.1:8000/` |




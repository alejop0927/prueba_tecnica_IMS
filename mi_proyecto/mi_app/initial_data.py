from mi_app.models import Usuario
from mi_app.services import crear_cuenta

def crear_usuarios_precargados():
    """
    Crea usuarios precargados en la base de datos.
    Incluye usuarios normales y administradores.
    """
    usuarios = [
        {
            "cedula": "1001",
            "nombre": "Juan",
            "apellido": "Perez",
            "correo": "juan@example.com",
            "celular": "3001234567",
            "rol": "USUARIO",
            "contraseña": "pass123"
        },
        {
            "cedula": "1002",
            "nombre": "Maria",
            "apellido": "Gomez",
            "correo": "maria@example.com",
            "celular": "3007654321",
            "rol": "USUARIO",
            "contraseña": "pass123"
        },
        {
            "cedula": "1000",
            "nombre": "Administrador",
            "apellido": "IMS",
            "correo": "admin@example.com",
            "celular": "3000000000",
            "rol": "ADMIN",
            "contraseña": "admin123"
        },
    ]

    for u in usuarios:

        if not Usuario.objects.filter(cedula=u["cedula"]).exists():
   
            mensaje = crear_cuenta(
                cedula=u["cedula"],
                nombre=u["nombre"],
                apellido=u["apellido"],
                correo=u["correo"],
                celular=u["celular"],
                rol=u["rol"],
                contraseña=u["contraseña"]
            )
            print(mensaje)
        else:
            print(f"Usuario {u['nombre']} ({u['cedula']}) ya existe.")

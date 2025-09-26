from mi_app.models import Usuario, Prestamo
from django.utils import timezone
from datetime import datetime, time


def crear_cuenta(cedula, nombre, apellido, correo, celular, rol, contraseña):
    if Usuario.objects.filter(cedula=cedula).exists():
        return "Error: La cédula ingresada ya está registrada"

    usuario = Usuario.objects.create(
        cedula=cedula,
        nombre=nombre,
        apellido=apellido,
        correo=correo,
        celular=celular,
        rol=rol,
        username=cedula
    )
    usuario.set_password(contraseña)
    usuario.save()
    return f"Usuario {usuario.nombre} ({usuario.rol}) fue creado exitosamente"


def Cambiar_contraseña(cedula, nueva_contraseña=None):
    try:
        usuario = Usuario.objects.get(cedula=cedula)
        usuario.set_password(nueva_contraseña)
        usuario.save()
        return "Contraseña cambiada exitosamente"
    except Usuario.DoesNotExist:
        return "Error: Usuario no encontrado"


def Iniciar_sesion(cedula, contraseña):
    usuario = Usuario.objects.filter(cedula=cedula).first()
    if not usuario:
        return "El usuario no existe"
    if not usuario.check_password(contraseña):
        return "Contraseña incorrecta"
    return "Inicio de sesión correcto"



def registrar_prestamo(cedula_usuario):
    usuario = Usuario.objects.filter(cedula=cedula_usuario).first()
    if not usuario:
        return "Error: Usuario no encontrado"
    
    prestamo = Prestamo.objects.create(
        usuario=usuario,
        fecha_prestamo=timezone.now(),
        devuelto=False
    )
    return f"Préstamo registrado para {usuario.nombre} ({usuario.cedula}) en {prestamo.fecha_prestamo}"


def finalizar_prestamo_usuario(cedula_usuario):
    usuario = Usuario.objects.filter(cedula=cedula_usuario).first()
    if not usuario:
        return "Error: Usuario no encontrado"

    prestamo = Prestamo.objects.filter(usuario=usuario, devuelto=False).first()
    if not prestamo:
        return f"Usuario {usuario.nombre} no tiene préstamos pendientes"
    
    prestamo.devuelto = True
    prestamo.fecha_devolucion = timezone.now()
    prestamo.save()
    return f"Préstamo de {usuario.nombre} finalizado correctamente"


def consultar_y_finalizar_prestamos(fecha_inicio, fecha_fin):
    """
    Devuelve usuarios con préstamos pendientes en un rango de fechas.
    """
  
    fecha_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d")
    fecha_inicio = datetime.combine(fecha_inicio.date(), time.min) 

    fecha_fin = datetime.strptime(fecha_fin, "%Y-%m-%d")
    fecha_fin = datetime.combine(fecha_fin.date(), time.max)  

    prestamos = Prestamo.objects.filter(
        fecha_prestamo__range=(fecha_inicio, fecha_fin),
        devuelto=False
    ).select_related('usuario')

    usuarios_dict = {}
    for p in prestamos:
        cedula = p.usuario.cedula
        if cedula not in usuarios_dict:
            usuarios_dict[cedula] = {
                'usuario': f"{p.usuario.nombre} {p.usuario.apellido or ''}",
                'prestamos': []
            }
        estado = "Devuelto" if p.devuelto else "Pendiente"
        usuarios_dict[cedula]['prestamos'].append(f"{p.fecha_prestamo.strftime('%Y-%m-%d %H:%M')} - {estado}")
    
    return usuarios_dict

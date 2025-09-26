from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from .models import Usuario, Prestamo
from .services import (
    Iniciar_sesion,
    crear_cuenta,
    Cambiar_contraseña,
    registrar_prestamo,
    finalizar_prestamo_usuario,
    consultar_y_finalizar_prestamos
)


def dashboard_view(request):
    cedula = request.session.get('usuario')
    if not cedula:
        return redirect('login')

    usuario = Usuario.objects.filter(cedula=cedula).first()
    if not usuario:
        return redirect('login')

    context = {
        'usuario_nombre': usuario.nombre,
        'usuario_rol': usuario.rol
    }
    return render(request, 'mi_app/dashboard.html', context)


def login_view(request):
    if request.method == 'POST':
        cedula = request.POST.get('cedula')
        contraseña = request.POST.get('contraseña')
        resultado = Iniciar_sesion(cedula, contraseña)
        if resultado == "Inicio de sesión correcto":
            request.session['usuario'] = cedula
            return redirect('dashboard')
        else:
            messages.error(request, resultado)
    return render(request, 'mi_app/login.html')

def logout_view(request):
    request.session.flush()
    return redirect('login')


def register_view(request):
    if request.method == 'POST':
        cedula = request.POST.get('cedula')
        nombre = request.POST.get('nombre')
        apellido = request.POST.get('apellido')
        correo = request.POST.get('correo')
        celular = request.POST.get('celular')
        rol = request.POST.get('rol', 'USUARIO')
        contraseña = request.POST.get('contraseña')
        resultado = crear_cuenta(cedula, nombre, apellido, correo, celular, rol, contraseña)
        messages.info(request, resultado)
        if "exitosamente" in resultado:
            return redirect('login')
    return render(request, 'mi_app/register.html')


def password_change_view(request):
    if request.method == 'POST':
        cedula = request.POST.get('cedula')
        nueva = request.POST.get('nueva_contraseña')
        resultado = Cambiar_contraseña(cedula, nueva)
        messages.info(request, resultado)
    return render(request, 'mi_app/password_change.html')


def prestamos_view(request):
    cedula = request.session.get('usuario')
    if not cedula:
        return redirect('login')

    usuario = Usuario.objects.filter(cedula=cedula).first()
    if not usuario:
        return redirect('login')


    if usuario.rol == 'USUARIO':
        if request.method == 'POST':
            resultado = registrar_prestamo(usuario.cedula)
            messages.info(request, resultado)
            return redirect('prestamos')
        return render(request, 'mi_app/prestamos_usuario.html')


    elif usuario.rol == 'ADMIN':
        fecha_inicio = request.GET.get('fecha_inicio')
        fecha_fin = request.GET.get('fecha_fin')
        prestamos = {}
        if fecha_inicio and fecha_fin:
            prestamos = consultar_y_finalizar_prestamos(fecha_inicio, fecha_fin)
        return render(request, 'mi_app/prestamos_admin.html', {'prestamos': prestamos})

def finalizar_prestamo_view(request, cedula_usuario):
    cedula = request.session.get('usuario')
    if not cedula:
        return redirect('login')

    usuario_actual = Usuario.objects.filter(cedula=cedula).first()
    if not usuario_actual or usuario_actual.rol != 'ADMIN':
        messages.error(request, "No tienes permisos para finalizar préstamos")
        return redirect('dashboard')

    resultado = finalizar_prestamo_usuario(cedula_usuario)
    messages.info(request, resultado)
    return redirect('prestamos')

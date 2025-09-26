from django.db import models
from django.utils import timezone
from django.contrib.auth.models import AbstractUser, Group, Permission

class Usuario(AbstractUser):
    ROLES = (
        ('USUARIO', 'Usuario'),
        ('ADMIN', 'Administrador'),
    )

    cedula = models.CharField(max_length=150, primary_key=True)
    nombre = models.CharField(max_length=150)
    apellido = models.CharField(max_length=150, null=True, blank=True)
    correo = models.EmailField(max_length=250, unique=True)
    celular = models.CharField(max_length=150)
    rol = models.CharField(max_length=10, choices=ROLES, default='USUARIO')

    groups = models.ManyToManyField(
        Group,
        related_name='usuario_set',
        blank=True,
        help_text='Grupos a los que pertenece este usuario.',
        verbose_name='groups'
    )

    user_permissions = models.ManyToManyField(
        Permission,
        related_name='usuario_permissions_set',
        blank=True,
        help_text='Permisos específicos para este usuario.',
        verbose_name='user permissions'
    )

    
    USERNAME_FIELD = 'cedula'
    REQUIRED_FIELDS = ['nombre', 'celular']

    class Meta:
        db_table = 'users'

    def save(self, *args, **kwargs):
     
        self.username = self.cedula
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.nombre} {self.apellido or ''} ({self.rol})"


class Prestamo(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    fecha_prestamo = models.DateTimeField(default=timezone.now)
    devuelto = models.BooleanField(default=False)
    fecha_devolucion = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'prestamos'
        ordering = ['-fecha_prestamo']

    def __str__(self):
        estado = "Devuelto" if self.devuelto else "Pendiente"
        return f"{self.usuario.nombre} ({self.usuario.cedula}) - {estado} - {self.fecha_prestamo.strftime('%Y-%m-%d %H:%M')}"

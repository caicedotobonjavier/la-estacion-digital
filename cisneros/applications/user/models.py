from django.db import models
#
from django.contrib.auth.models import PermissionsMixin, AbstractBaseUser
#
from .managers import UserManager
# Create your models here.

class User(AbstractBaseUser, PermissionsMixin):
    ROL_CHOICES = (
    ('suscriptor', 'Suscriptor'),
    ('dueno', 'Dueño de negocio'),
    ('admin', 'Administrador'),
    )

    email = models.EmailField('Email', max_length=254, unique=True)
    nombres = models.CharField('Nombres', max_length=100, null=True, blank=True)
    apellidos = models.CharField('Apellidos', max_length=100, null=True, blank=True)
    telefono = models.CharField('Telefono', max_length=20, null=True, blank=True)

    rol = models.CharField(max_length=20, choices=ROL_CHOICES, default='suscriptor')

    # preferencias de notificación
    recibir_promociones = models.BooleanField(default=False)
    recibir_sorteos = models.BooleanField(default=False)
    recibir_novedades = models.BooleanField(default=False)

    creado = models.DateTimeField('Registro', auto_now_add=True, null=True, blank=True)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    REQUIRED_FIELDS = ['nombres', 'apellidos']
    USERNAME_FIELD = 'email'

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return self.email

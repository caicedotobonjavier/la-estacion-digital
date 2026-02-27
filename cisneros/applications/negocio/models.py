from django.db import models
#
from model_utils.models import TimeStampedModel
#
from applications.user.models import User
#
from ckeditor_uploader.fields import RichTextUploadingField
#
from django.conf import settings
#
from django.core.validators import MinValueValidator, MaxValueValidator
#
from django.db.models import Avg
# Create your models here.

class Categoria(TimeStampedModel):
    nombre = models.CharField('Nombre Categoria', max_length=100)
    slug = models.SlugField(unique=True)
    descripcion = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Categoria'
        verbose_name_plural = 'Categorias'

    def __str__(self):
        return self.nombre



class Negocio(TimeStampedModel):
    nombre = models.CharField('Nombre Negocio', max_length=100)
    slug = models.SlugField(unique=True)
    descripcion = RichTextUploadingField('Descripcion', blank=True)
    direccion = models.CharField('Direccion', max_length=255)
    telefono = models.CharField('Telefono', max_length=30, blank=True)
    email = models.EmailField('Email', max_length=254, blank=True, unique=True)
    categoria  = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='negocios')
    propietario = models.ForeignKey(User, on_delete=models.SET_NULL, blank=True, null=True)
    activo = models.BooleanField(default=True)
    visitas = models.PositiveIntegerField(default=0)
    
    whatsapp = models.CharField(max_length=20, blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)
    pagina_web = models.URLField(blank=True, null=True)
    video_youtube = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        help_text="Solo el ID del video. Ej: 3P4JmDWgVu0"
    )

    mapa_url = models.URLField(blank=True, null=True)

    class Meta:
        verbose_name = 'Negocio'
        verbose_name_plural = 'Negocios'   
    

    def promedio_calificacion(self):
        promedio = self.resenas.aggregate(prom=Avg('calificacion'))['prom']
        return round(promedio, 1) if promedio else 0

    def total_resenas(self):
        return self.resenas.count()


    def __str__(self):
        return self.nombre



class FotoNegocio(TimeStampedModel):
    negocio = models.ForeignKey(Negocio, on_delete=models.CASCADE, related_name='fotos')
    imagen = models.ImageField('Foto', upload_to='negocios/')
    descripcion = models.TextField('Descripcion', blank=True)


    class Meta:
        verbose_name = 'FotoNegocio'
        verbose_name_plural = 'FotoNegocios'
    
    def __str__(self):
        return f'Imagen de {self.negocio.nombre}'



class Horario(TimeStampedModel):

    DIAS = [
        ('lunes', 'Lunes'),
        ('martes', 'Martes'),
        ('miercoles', 'Miercoles'),
        ('jueves', 'Jueves'),
        ('viernes', 'Viernes'),
        ('sabado', 'Sabado'),
        ('domingo', 'Domingo'),
    ]


    negocio = models.ForeignKey(Negocio, on_delete=models.CASCADE, related_name='horarios')
    dia = models.CharField('Dia', max_length=20, choices=DIAS)
    hora_apertura = models.TimeField('Hora Apertura')
    hora_cierre = models.TimeField('Hora Cierre')
    cerrado = models.BooleanField('Cerrado', default=False)

    class Meta:
        verbose_name = 'Horario'
        verbose_name_plural = 'Horarios'
    

    def __str__(self):
        return f'{self.negocio.nombre} - {self.dia}'



class Servicio(TimeStampedModel):
    negocio = models.ForeignKey(Negocio, on_delete=models.CASCADE, related_name='servicios')
    nombre = models.CharField('Servicio', max_length=150)
    descripcion = models.TextField('Descripcion', blank=True)

    class Meta:
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'
    

    def __str__(self):
        return self.nombre




class Resena(TimeStampedModel):
    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='resenas'
    )

    negocio = models.ForeignKey(
        Negocio,
        on_delete=models.CASCADE,
        related_name='resenas'
    )

    calificacion = models.IntegerField('Calificacion',
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )

    comentario = models.TextField('Comentario', blank=True)

    creada = models.DateTimeField('Fecha', auto_now_add=True)

    class Meta:
        verbose_name = 'Reseña'
        verbose_name_plural = 'Reseñas'
        unique_together = ('usuario', 'negocio')
        ordering = ['-creada']

    def __str__(self):
        return f"{self.usuario.email} - {self.negocio.nombre}"
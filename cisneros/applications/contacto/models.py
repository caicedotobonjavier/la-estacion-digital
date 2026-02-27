from django.db import models
#
from model_utils.models import TimeStampedModel
# Create your models here.


class Contacto(TimeStampedModel):
    TIPO_MENSAJE_CHOICE = (
        ('info', 'Solicitud de Información'),
        ('sugerencia', 'Sugerencia'),
        ('reclamo', 'Reclamo'),
        ('soporte', 'Soporte Técnico'),
        ('comerical', 'Propuesta Comercial'),
    )


    ESTADO_CHOICES = (
        ('nuevo', 'Nuevo'),
        ('leido', 'Leído'),
        ('respondido', 'Respondido'),
    )


    nombre = models.CharField('Nombre del remitente', max_length=200)
    email = models.EmailField('Correo Electronico', max_length=254)
    telefono = models.CharField('Telefono Contacto', max_length=20, blank=True, null=True)
    tipo_mensaje = models.CharField('Tipo Mensaje', max_length=20, choices=TIPO_MENSAJE_CHOICE, default='info')
    asunto = models.CharField('Asunto', max_length=200)
    mensaje = models.TextField('Mensaje')
    estado = models.CharField('Estado Mensaje', max_length=20, choices=ESTADO_CHOICES, default='nuevo')


    class Meta:
        verbose_name = 'Mensaje de Contacto'
        verbose_name_plural = 'Mensajes de Contacto'
        ordering = ['-created']
    

    def __str__(self):
        return f'{self.nombre} - {self.asunto}'

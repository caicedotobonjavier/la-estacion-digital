from django.db import models
#
from django.utils.text import slugify
#
from model_utils.models import TimeStampedModel
#
from ckeditor_uploader.fields import RichTextUploadingField
#
from applications.negocio.models import Negocio

class Patrocinado(TimeStampedModel):
    negocio = models.ForeignKey(
        Negocio,
        on_delete=models.CASCADE,
        related_name='patrocinios'
    )

    slug = models.SlugField(unique=True, blank=True)

    activo = models.BooleanField(default=True)
    clics = models.PositiveIntegerField(default=0)

    fecha_creacion = models.DateTimeField(auto_now_add=True, blank=True)

    class Meta:
        verbose_name = 'Patrocinio'
        verbose_name_plural = 'Patrocinios'
        ordering = ['-fecha_creacion']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.negocio.nombre)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Patrocinado - {self.negocio.nombre}"
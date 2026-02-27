from django.contrib import admin
#
from .models import Contacto
# Register your models here.


class ContactoAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nombre',
        'email',
        'telefono',
        'tipo_mensaje',
        'asunto',
        'mensaje',
        'created',
        'estado',
    )


admin.site.register(Contacto, ContactoAdmin)

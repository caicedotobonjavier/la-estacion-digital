from django.contrib import admin
#
from .models import Patrocinado


class PatrocinadoAdmin(admin.ModelAdmin):
    list_display = (
        'negocio', 
        'activo', 
        'clics', 
        'fecha_creacion'
    )
    list_filter = ('activo',)
    search_fields = ('negocio__nombre',)
    readonly_fields = ('clics',)

admin.site.register(Patrocinado, PatrocinadoAdmin)
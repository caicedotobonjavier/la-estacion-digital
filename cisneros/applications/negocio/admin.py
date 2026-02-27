from django.contrib import admin
from .models import Categoria, Negocio, FotoNegocio, Horario, Servicio, Resena


# =========================
# CATEGORIA
# =========================

class CategoriaAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nombre',
        'slug',
        'descripcion',
    )

admin.site.register(Categoria, CategoriaAdmin)


# =========================
# NEGOCIO
# =========================

class NegocioAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'nombre',
        'slug',
        #'descripcion',
        'direccion',
        'telefono',
        'email',
        'categoria',
        'propietario',
        'activo',
        'visitas',
        'whatsapp',
        'instagram',
        'facebook',
        'pagina_web',
        'video_youtube',
        'mapa_url',
    )

    # 🔒 Solo mostrar su negocio
    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs

        return qs.filter(propietario=request.user)

    # 🔒 Solo puede editar el suyo
    def has_change_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True

        if obj and obj.propietario == request.user:
            return True

        return False

    # 🔒 Solo puede eliminar el suyo
    def has_delete_permission(self, request, obj=None):
        if request.user.is_superuser:
            return True

        if obj and obj.propietario == request.user:
            return True

        return False

    # 🔒 No permitir crear nuevos negocios
    def has_add_permission(self, request):
        if request.user.is_superuser:
            return True
        return False
    

    def get_readonly_fields(self, request, obj=None):
        if request.user.is_superuser:
            return []
        return ('activo', 'visitas', 'propietario', 'categoria')


admin.site.register(Negocio, NegocioAdmin)


# =========================
# FOTO NEGOCIO
# =========================

class FotoNegocioAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'negocio',
        'imagen',
        'descripcion',
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs

        return qs.filter(negocio__propietario=request.user)

    # 🔒 Evita asignar fotos a negocios de otros
    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "negocio" and not request.user.is_superuser:
            kwargs["queryset"] = Negocio.objects.filter(propietario=request.user)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


admin.site.register(FotoNegocio, FotoNegocioAdmin)


# =========================
# HORARIO
# =========================

class HorarioAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'negocio',
        'dia',
        'hora_apertura',
        'hora_cierre',
        'cerrado',
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs

        return qs.filter(negocio__propietario=request.user)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "negocio" and not request.user.is_superuser:
            kwargs["queryset"] = Negocio.objects.filter(propietario=request.user)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


admin.site.register(Horario, HorarioAdmin)


# =========================
# SERVICIO
# =========================

class ServicioAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'negocio',
        'nombre',
        'descripcion',
    )

    def get_queryset(self, request):
        qs = super().get_queryset(request)

        if request.user.is_superuser:
            return qs

        return qs.filter(negocio__propietario=request.user)

    def formfield_for_foreignkey(self, db_field, request, **kwargs):
        if db_field.name == "negocio" and not request.user.is_superuser:
            kwargs["queryset"] = Negocio.objects.filter(propietario=request.user)
        return super().formfield_for_foreignkey(db_field, request, **kwargs)


admin.site.register(Servicio, ServicioAdmin)


class ResenaAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'usuario', 
        'negocio', 
        'calificacion', 
        'comentario', 
        'creada',
    )


admin.site.register(Resena, ResenaAdmin)

# =========================
# PERSONALIZACIÓN PANEL
# =========================

admin.site.site_header = "Panel Administrativo La Estación Digital"
admin.site.site_title = "Administración"
admin.site.index_title = "Bienvenido al sistema"

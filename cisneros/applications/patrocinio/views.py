from django.views import View
from django.shortcuts import get_object_or_404, redirect
from django.db.models import F
from .models import Patrocinado


class ClickPatrocinadoView(View):

    def get(self, request, slug):
        patrocinado = get_object_or_404(
            Patrocinado,
            slug=slug,
            activo=True
        )

        # Incremento seguro (evita errores en concurrencia)
        Patrocinado.objects.filter(pk=patrocinado.pk).update(
            clics=F('clics') + 1
        )

        # Redirige al detalle del negocio
        return redirect(
            'negocio_detalle',
            slug=patrocinado.negocio.slug
        )
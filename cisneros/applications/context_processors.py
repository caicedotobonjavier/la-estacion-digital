from applications.negocio.models import Categoria
#
from applications.patrocinio.models import Patrocinado

#
from django.utils import timezone

def categorias_menu(request):
    categorias = Categoria.objects.all()
    return {
        'categorias_menu': categorias
    }


def fecha(request):
    now = timezone.now()
    return {
        'now' : now
    }


def patrocinado_activo(request):
    patrocinado = Patrocinado.objects.filter(activo=True).first()
    return {
        'patrocinado_activo': patrocinado
    }
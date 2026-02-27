from django.shortcuts import render
#
from django.views.generic import TemplateView, ListView, DetailView
#
from .models import Negocio, FotoNegocio, Horario, Servicio, Categoria, Resena
#
from django.http import JsonResponse
#
from django.db.models import Q
#
from django.db.models import F
#
from django.db.models import Sum
#
from django.views.generic.edit import FormMixin
#
from django.urls import reverse
#
from django.contrib import messages
#
from .forms import ResenaForm
#
from django.urls import reverse_lazy
#
from django.shortcuts import redirect
#
from django.db.models import Avg, Count
#
from django.db.models.functions import Round
# Create your views here.

class InicioView(TemplateView):
    template_name = 'negocio/inicio.html'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['total_negocios'] = Negocio.objects.count()
        context['total_categorias'] = Categoria.objects.count()
        context['total_visitas'] = Negocio.objects.aggregate(
            total=Sum('visitas')
        )['total'] or 0

        return context



class NegocioCategoriaView(ListView):
    template_name = 'negocio/por_categoria.html'
    context_object_name = 'negocios'


    def get_queryset(self):
        return Negocio.objects.filter(
            categoria__slug = self.kwargs['slug'],
            activo = True
        ).annotate(
        promedio_calificacion=Round(Avg('resenas__calificacion'), 1),
        promedio_entero=Round(Avg('resenas__calificacion')),
        total_resenas=Count('resenas')
        ).order_by('id')
    

    
    def get_context_data(self, **kwargs):
        context = super(NegocioCategoriaView, self).get_context_data(**kwargs)
        context['categoria'] = Categoria.objects.get(slug=self.kwargs['slug'])
        return context
    
    

    

class DetalleNegocioView(FormMixin, DetailView):
    template_name = 'negocio/detalle_negocio.html'
    context_object_name = 'negocio'
    form_class = ResenaForm

    
    def get_success_url(self):
        return reverse('negocio_app:detalle_negocio', kwargs={'slug': self.kwargs['slug']})


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        negocio = self.object
        resenas = negocio.resenas.select_related('usuario')

        promedio = resenas.aggregate(prom=Avg('calificacion'))['prom'] or 0
        total = resenas.count()

        context['resenas'] = resenas
        context['promedio'] = round(promedio, 1)
        context['total_resenas'] = total

        if self.request.user.is_authenticated and self.request.user.rol == "suscriptor":
            context['form'] = self.get_form()

        return context
    

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        if not request.user.is_authenticated or request.user.rol != "suscriptor":
            return redirect('login')

        form = self.get_form()

        if form.is_valid():

            calificacion = form.cleaned_data['calificacion']
            comentario = form.cleaned_data['comentario']

            # 🔥 Crear o actualizar reseña
            Resena.objects.update_or_create(
                usuario=request.user,
                negocio=self.object,
                defaults={
                    'calificacion': calificacion,
                    'comentario': comentario,
                }
            )

            return redirect(self.get_success_url())

        return self.form_invalid(form)


    def get_queryset(self):
        return Negocio.objects.filter(
            slug = self.kwargs['slug']
        )
    

    def get_object(self):
        obj = super().get_object()
        obj.visitas = F('visitas') + 1
        obj.save(update_fields=['visitas'])
        obj.refresh_from_db()
        return obj
    







def buscar_negocios_ajax(request):
    query = request.GET.get('q', '')
    resultados = []
    
    if query:
        # Buscar negocios
        negocios = Negocio.objects.filter(
            Q(nombre__icontains=query)
        )[:5]
        
        for negocio in negocios:
            resultados.append({
                'tipo': 'negocio',
                'slug': negocio.slug,
                'nombre': negocio.nombre,
                'url': f"/detalle-negocio/{negocio.slug}/"
            })
        
        # Buscar categorías
        categorias = Categoria.objects.filter(
            Q(nombre__icontains=query)
        )[:5]
        
        for categoria in categorias:
            resultados.append({
                'tipo': 'categoria',
                'slug': categoria.slug,
                'nombre': categoria.nombre,
                'url': f"/categoria/{categoria.slug}/"
            })
        
        # Opcional: ordenar resultados (negocios primero, luego categorías)
        # o puedes mantener el orden en que se agregaron
        
        return JsonResponse(resultados, safe=False)
    
    return JsonResponse([], safe=False)
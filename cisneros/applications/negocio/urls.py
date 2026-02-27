from django.urls import path
#
from . import views

app_name = 'negocio_app'


urlpatterns = [
    path('', views.InicioView.as_view(), name='inicio'),
    path('categoria/<slug:slug>/', views.NegocioCategoriaView.as_view(), name='negocios_por_categoria'),
    path('detalle-negocio/<slug:slug>/', views.DetalleNegocioView.as_view(), name='detalle_negocio'),
    path('buscar-ajax/', views.buscar_negocios_ajax, name='buscar_ajax'),
]

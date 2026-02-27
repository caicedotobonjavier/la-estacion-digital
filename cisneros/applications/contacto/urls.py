from django.urls import path
#
from . import views

app_name = 'contacto_app'


urlpatterns = [
    path('contacto', views.ContactoView.as_view(), name='contacto'),
    path('acercade', views.AcercaDeView.as_view(), name='acercade'),
]

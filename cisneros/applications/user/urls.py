from django.urls import path, re_path, include
#
from . import views

app_name = 'user_app'

urlpatterns = [
    path('login', views.LoginView.as_view(), name='login'),
    path('logout', views.LogoutView.as_view(), name='logout'),
    path('registrar-usuario', views.CrearUsuarioView.as_view(), name='nuevo_usuario'),
    path('registrar-suscriptor', views.SuscribirseView.as_view(), name='suscribirse'),
    path('cambiar-password', views.CambiarContrasenaView.as_view(), name='nueva_contrasena'),
]
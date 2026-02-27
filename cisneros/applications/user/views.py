from django.shortcuts import render
#
from .models import User
#
from django.views.generic import FormView, View
#
from .forms import LoginForm, CrearUsuarioForm, CambiarContrasenaForm, SuscriptoresForm
#
from django.contrib.auth import login, logout, authenticate
#
from django.urls import reverse_lazy, reverse
#
from django.http import HttpResponseRedirect
#
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
#
from django.core.exceptions import PermissionDenied
#
from django.contrib import messages
# Create your views here.


class LoginView(FormView):
    form_class = LoginForm
    template_name = 'users/login.html'
    success_url = reverse_lazy(
        'negocio_app:inicio'
    )


    def form_valid(self, form):
        usuario = form.cleaned_data['email']
        contrasena = form.cleaned_data['password']
        user = authenticate(
            email=usuario, 
            password=contrasena
        )
        login(self.request, user)

        return super().form_valid(form)



class LogoutView(View):
    def get(self, request):
        logout(request)

        return HttpResponseRedirect(
            reverse(
                'negocio_app:inicio'
            )
        )




class CrearUsuarioView(LoginRequiredMixin, UserPassesTestMixin, FormView):
    form_class = CrearUsuarioForm
    template_name = 'users/crear-user.html'
    login_url = (
        'user_app:login'
    )
    success_url = reverse_lazy(
        'negocio_app:inicio'
    )

    # 🔐 Solo permitir superadmin
    def test_func(self):
        return self.request.user.is_superuser

    # 🔐 Si no es superadmin → error 403
    def handle_no_permission(self):
        raise PermissionDenied


    def form_valid(self, form):
        email = form.cleaned_data['email']
        nombres = form.cleaned_data['nombres']
        apellidos = form.cleaned_data['apellidos']
        password = form.cleaned_data['password']
        User.objects.create_user(
            email=email,
            nombres=nombres,
            apellidos=apellidos,
            password=password
        )
        return super(CrearUsuarioView, self).form_valid(form)



class CambiarContrasenaView(FormView):
    form_class = CambiarContrasenaForm
    template_name = 'users/cambiar_contrasena.html'
    success_url = reverse_lazy('negocio_app:inicio')


     #intercepto los kwargs para pasarle al formulario el usuario, asi puedo usarlo en los forms
    def get_form_kwargs(self):
        kwargs = super(CambiarContrasenaView, self).get_form_kwargs()
        kwargs.update({'user': self.request.user})
        return kwargs
    

    def form_valid(self, form):

        user = self.request.user
        password = form.cleaned_data['new_password']

        user.set_password(password)
        user.save()

        logout(self.request)

        return super(CambiarContrasenaView, self).form_valid(form)



class SuscribirseView(FormView):
    form_class = SuscriptoresForm
    template_name = 'users/crear_suscriptor.html'
    success_url = reverse_lazy('negocio_app:inicio')


    def form_valid(self, form):
        email = form.cleaned_data['email']
        nombres = form.cleaned_data['nombres']
        apellidos = form.cleaned_data['apellidos']
        telefono = form.cleaned_data['telefono']
        recibir_promociones = form.cleaned_data['recibir_promociones']
        recibir_sorteos = form.cleaned_data['recibir_sorteos']
        recibir_novedades = form.cleaned_data['recibir_novedades']
        password = '123456789'

        User.objects.create_user(
            email = email,
            nombres = nombres,
            apellidos = apellidos,
            telefono = telefono,
            password = password,
            recibir_promociones = recibir_promociones, 
            recibir_sorteos = recibir_sorteos, 
            recibir_novedades = recibir_novedades
        )
        
        messages.success(self.request, "Te suscribiste correctamente 🎉")

        return super(SuscribirseView, self).form_valid(form)
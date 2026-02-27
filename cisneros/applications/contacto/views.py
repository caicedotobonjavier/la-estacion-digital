from django.shortcuts import render
#
from django.views.generic import FormView, TemplateView
#
from .forms import ContactoForm
#
from django.urls import reverse_lazy
#
from .models import Contacto
#
from django.contrib import messages
# Create your views here.


class ContactoView(FormView):
    form_class = ContactoForm
    template_name = 'contacto/nuevo-contacto.html'
    success_url = reverse_lazy('negocio_app:inicio')



    def form_valid(self, form):
        nombre = form.cleaned_data['nombre']
        email = form.cleaned_data['email']
        telefono = form.cleaned_data['telefono']
        tipo_mensaje = form.cleaned_data['tipo_mensaje']
        asunto = form.cleaned_data['asunto']
        mensaje = form.cleaned_data['mensaje']

        Contacto.objects.create(
            nombre = nombre,
            email = email,
            telefono = telefono,
            tipo_mensaje = tipo_mensaje,
            asunto = asunto,
            mensaje=mensaje
        )

        messages.success(self.request, "Tu mensaje fue enviado con éxito.")

        return super(ContactoView, self).form_valid(form)



class AcercaDeView(TemplateView):
    template_name = 'contacto/acercade.html'
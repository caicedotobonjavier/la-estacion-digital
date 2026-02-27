from django import forms
#
from .models import Contacto


class ContactoForm(forms.ModelForm):
    class Meta:
        model = Contacto
        fields = (
            'nombre',
            'email',
            'telefono',
            'tipo_mensaje',
            'asunto',
            'mensaje'
        )

        widgets = {
            'mensaje': forms.Textarea(attrs={'rows': 6}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
from django import forms
#
from .models import User
#
from django.contrib.auth import authenticate


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget= forms.EmailInput(
            attrs={
                'placeholder' : 'Email de Usuario'
            })
    )

    password = forms.CharField(
        widget= forms.PasswordInput(
            attrs={
                'placeholder' : 'Contraseña'
            }
        ),
    )


    def clean(self):
        cleaned_data = super(LoginForm, self).clean()
        email = cleaned_data['email']
        password = cleaned_data['password']

        user = authenticate(email=email, password=password)
        if not user:
            raise forms.ValidationError('Correo electrónico o contraseña incorrectos')
        
        return self.cleaned_data





class CrearUsuarioForm(forms.ModelForm):

    password = forms.CharField(
        label='Contraseña',
        widget=forms.PasswordInput(
            attrs={'placeholder': 'Ingrese contraseña'}
        )
    )

    confirmar_password = forms.CharField(
        label='Confirmar Contraseña',
        widget=forms.PasswordInput(
            attrs={'placeholder': 'Confirmar contraseña'}
        )
    )

    class Meta:
        model = User
        fields = (
            'email',
            'nombres',
            'apellidos',
        )
        widgets = {
            'email': forms.EmailInput(attrs={'placeholder': 'Email del usuario'}),
            'nombres': forms.TextInput(attrs={'placeholder': 'Nombres del usuario'}),
            'apellidos': forms.TextInput(attrs={'placeholder': 'Apellidos del usuario'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Agregar clase Bootstrap a todos los campos
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirmar = cleaned_data.get("confirmar_password")

        if password and confirmar and password != confirmar:
            raise forms.ValidationError("Las contraseñas no coinciden.")

        return cleaned_data
    

    def clean_password(self):
        password = self.cleaned_data['password']
        if len(password) < 8:
            raise forms.ValidationError('Las contraseñas deben tener minimo 8 digitos')
        return password




class CambiarContrasenaForm(forms.Form):
    password = forms.CharField(
        label='Contraseña Actual',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Contraseña Actual'
        })
    )

    new_password = forms.CharField(
        label='Nueva Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Nueva Contraseña',
            'id': 'newPassword'
        })
    )

    confirm_password = forms.CharField(
        label='Confirmar Nueva Contraseña',
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirmar Nueva Contraseña'
        })
    )


    def __init__(self, user, *args, **kwargs):     
        self.usuario_actual = user
        super(CambiarContrasenaForm, self).__init__(*args, **kwargs)


    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get("new_password")
        confirm_password = cleaned_data.get("confirm_password")


        usuario = authenticate(email=self.usuario_actual, password=cleaned_data.get("password"))
        
        if not usuario:
            self.add_error("password", "La contraseña actual no es correcta.")
        
        if len(new_password) < 8:
            self.add_error("password", "La contraseña debe tener minimo 8 digitos.")

        if new_password != confirm_password:
            self.add_error("new_password", "Las contraseñas no coinciden.")    

        return self.cleaned_data
    


class SuscriptoresForm(forms.ModelForm):
    email = forms.CharField(
        required=True,
        widget=forms.EmailInput(
                attrs = {
                    'placeholder' : 'Ingrese su correo electronico',
                    'class': 'form-control'
                }                    
            )        
    )

    nombres = forms.CharField(
        required=True,
        widget=forms.TextInput(
                attrs = {
                    'placeholder' : 'Ingrese su nombre',
                    'class': 'form-control'
                }                    
            )        
    )


    apellidos = forms.CharField(
        required=True,
        widget=forms.TextInput(
                attrs = {
                    'placeholder' : 'Ingrese su apellido',
                    'class': 'form-control'
                }                    
            )        
    )


    telefono = forms.CharField(
        required=True,
        widget=forms.TextInput(
                attrs = {
                    'placeholder' : 'Telefono contacto',
                    'class': 'form-control'
                }                    
            )        
    )

    class Meta:
        model = User
        fields = (
            'email',
            'nombres',
            'apellidos',
            'telefono',
            'recibir_promociones',
            'recibir_sorteos',
            'recibir_novedades',
        )

        widgets = {
                      
            'recibir_promociones': forms.CheckboxInput(
                attrs={
                    'class': 'form-check-input'
                }
            ),
            'recibir_sorteos': forms.CheckboxInput(
                attrs={
                    'class': 'form-check-input'
                }
            ),
            'recibir_novedades': forms.CheckboxInput(
                attrs={
                    'class': 'form-check-input'
                }
            ),
        }


    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get('email')
        

        usuario = User.objects.filter(
            email = email
        ).first()

        if usuario:
            self.add_error('email', f'El correo {self.cleaned_data['email']} ya se encuentra registrado en nuestro sistema')
        

        return cleaned_data
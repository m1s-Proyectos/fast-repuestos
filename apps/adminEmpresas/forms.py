
from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.hashers import make_password
from .models import EmpresaAdmin
import re


class EmpresaAdminForm(forms.ModelForm):
    confirmar_contraseña = forms.CharField(
        widget=forms.PasswordInput(),
        label="Confirmar contraseña"
    )


    class Meta:
        model = EmpresaAdmin
        fields = ['nombre', 'apellido', 'nombre_empresa', 'telefono', 'email', 'contraseña']
        widgets = {
            'contraseña': forms.PasswordInput()
        }

    def clean_contraseña(self):
        contraseña = self.cleaned_data.get('contraseña')
        
        if not contraseña:
            raise ValidationError('Este campo es obligatorio.')

        if len(contraseña) < 8:
            raise ValidationError('La contraseña debe tener al menos 8 caracteres.')

        if not re.search(r'[A-Z]', contraseña):
            raise ValidationError('Debe contener al menos una letra mayúscula.')

        
        if not re.search(r'[0-9]', contraseña):
            raise ValidationError('Debe contener al menos un número.')

        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', contraseña):
            raise ValidationError('Debe contener al menos un símbolo especial.')

        return contraseña

    def clean(self):
        cleaned_data = super().clean()
        contraseña = cleaned_data.get('contraseña')
        confirmar = cleaned_data.get('confirmar_contraseña')

        if contraseña and confirmar and contraseña != confirmar:
            self.add_error('confirmar_contraseña', 'Las contraseñas no coinciden.')

    def save(self, commit=True):
        instancia = super().save(commit=False)
        instancia.contraseña = make_password(self.cleaned_data['contraseña']) 
        if commit:
            instancia.save()
        return instancia



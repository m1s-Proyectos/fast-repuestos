


from django import forms
import re
from .models import Empresa

class EmpresaExtraDataForm(forms.Form):
    numero_registro = forms.CharField(
        label='Número de Registro Mercantil',
        max_length=15,
        help_text='Formato: RM-0000-000000',
        widget=forms.TextInput(attrs={'placeholder': 'RM-0000-000000'})
    )
    nit_legal = forms.CharField(
        max_length=17,
        help_text='Formato: 0000-000000-000-0',
        widget=forms.TextInput(attrs={'placeholder': '0000-000000-000-0'})
    )
    contacto = forms.CharField(
        max_length=13,
        widget=forms.TextInput(attrs={'placeholder': '503 0000-0000'})
    )
    correo = forms.EmailField(
        disabled=True,  
        required=False,  
        widget=forms.EmailInput(attrs={'placeholder': 'juan@empresa.com'})
    )
    direccion = forms.CharField(
        max_length=255,
        widget=forms.TextInput(attrs={'placeholder': 'Colonia Escalón, San Salvador'})
    )

    def clean_numero_registro(self):
        valor = self.cleaned_data['numero_registro'].strip()
        if not re.match(r'^RM-\d{4}-\d{6}$', valor):
            raise forms.ValidationError('Formato inválido. Use RM-0000-000000.')
        if Empresa.objects.filter(numero_registro=valor).exists():
            raise forms.ValidationError('Este número de registro ya está registrado.')
        return valor

    def clean_nit_legal(self):
        valor = self.cleaned_data['nit_legal'].strip()
        if not re.match(r'^\d{4}-\d{6}-\d{3}-\d$', valor):
            raise forms.ValidationError('Formato inválido. Use 0000-000000-000-0.')
        if Empresa.objects.filter(nit_legal=valor).exists():
            raise forms.ValidationError('Este NIT ya está registrado.')
        return valor

    def clean_contacto(self):
        valor = self.cleaned_data['contacto'].strip()
        if not re.match(r'^503 \d{4}-\d{4}$', valor):
            raise forms.ValidationError('Formato inválido. Use 503 0000-0000.')
        if Empresa.objects.filter(contacto=valor).exists():
            raise forms.ValidationError('Este contacto ya está registrado.')
        return valor

class EmpresaForm(forms.ModelForm):
    class Meta:
        model = Empresa
        fields = ['numero_registro', 'nit_legal', 'contacto', 'correo', 'direccion']
        widgets = {
            'numero_registro': forms.TextInput(attrs={'placeholder': 'RM-0000-000000'}),
            'nit_legal': forms.TextInput(attrs={'placeholder': '0000-000000-000-0'}),
            'contacto': forms.TextInput(attrs={'placeholder': '504 0000-0000'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'juan@empresa.com'}),
            'direccion': forms.TextInput(attrs={'placeholder': 'Colonia Escalón, San Salvador'}),
        }

   

  
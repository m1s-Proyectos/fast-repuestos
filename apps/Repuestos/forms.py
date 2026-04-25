# apps/Repuestos/forms.py
from django import forms
from .models import Repuesto, CatalogoRepuesto, Categoria

class CatalogoRepuestoChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        return f"{obj.nombre} - {obj.marca}"


class RepuestoForm(forms.ModelForm):
    catalogo_repuesto = CatalogoRepuestoChoiceField(
        queryset=CatalogoRepuesto.objects.select_related('categoria').all(),
        label="¿Qué repuesto agregará?",
        widget=forms.Select(attrs={'class': 'form-control'}),
    )

    class Meta:
        model = Repuesto
        fields = ['catalogo_repuesto', 'precio', 'descripcion_empaquetado', 'imagen', 'stock']
        widgets = {
            'descripcion_empaquetado': forms.Textarea(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'imagen': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class FiltroRepuestosForm(forms.Form):
    nombre = forms.CharField(
        required=False,
        label="Nombre del repuesto",
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    categoria = forms.ModelChoiceField(
        queryset=Categoria.objects.all(),
        required=False,
        label="Categoría",
        widget=forms.Select(attrs={'class': 'form-control'})
    )


from django import forms
from .models import Reclamo, PerfilUsuario

class ReclamoForm(forms.ModelForm):
    perfil = forms.ModelChoiceField(
        queryset=PerfilUsuario.objects.all(),
        label="Asignar a",
        widget=forms.Select(attrs={'class': 'form-select'})
    )

    class Meta:
        model = Reclamo
        fields = ['titulo', 'descripcion', 'perfil']  # agregamos perfil
        widgets = {
            'titulo': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Título del reclamo'}),
            'descripcion': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Describe tu reclamo'}),
        }
        labels = {
            'titulo': 'Título',
            'descripcion': 'Descripción',
        }


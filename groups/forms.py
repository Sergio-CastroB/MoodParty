from django import forms
from .models import Group


class GroupForm(forms.ModelForm):
    """Formulario para crear y editar parches."""

    class Meta:
        model = Group
        fields = ['name', 'description', 'max_members']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej: Los parceros de la 80'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Cuéntale a la gente de qué va el parche...'
            }),
            'max_members': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': '2',
                'placeholder': 'Dejar vacío = sin límite'
            }),
        }
        labels = {
            'name': 'Nombre del parche',
            'description': 'Descripción (opcional)',
            'max_members': 'Cupo máximo (opcional)',
        }

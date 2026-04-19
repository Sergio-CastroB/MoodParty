from django import forms
from .models import Event


class EventForm(forms.ModelForm):
    """Formulario para crear y editar eventos."""

    date = forms.DateTimeField(
        widget=forms.DateTimeInput(
            attrs={'type': 'datetime-local', 'class': 'form-control'},
            format='%Y-%m-%dT%H:%M'
        ),
        input_formats=['%Y-%m-%dT%H:%M'],
        label='Fecha y hora'
    )

    class Meta:
        model = Event
        fields = [
            'title', 'description', 'location',
            'latitude', 'longitude', 'date', 'mood',
            'max_capacity', 'image'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre del evento'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'location': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dirección o lugar'}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.00000001'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.00000001'}),
            'mood': forms.Select(attrs={'class': 'form-select'}),
            'max_capacity': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Título',
            'description': 'Descripción',
            'location': 'Ubicación',
            'latitude': 'Latitud (opcional)',
            'longitude': 'Longitud (opcional)',
            'mood': 'Ambiente / Tipo',
            'max_capacity': 'Cupo máximo (opcional)',
            'image': 'Imagen del evento (opcional)',
        }

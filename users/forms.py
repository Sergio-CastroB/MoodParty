from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import UserProfile


class RegistroForm(UserCreationForm):
    """Formulario de registro extendido con campos extra."""
    email = forms.EmailField(required=True, label='Correo electrónico')
    first_name = forms.CharField(max_length=50, required=True, label='Nombre')
    last_name = forms.CharField(max_length=50, required=True, label='Apellido')
    ciudad = forms.CharField(max_length=100, required=False, label='Ciudad')
    telefono = forms.CharField(max_length=20, required=False, label='Teléfono')
    rol = forms.ChoiceField(
        choices=UserProfile.ROLE_CHOICES,
        label='Tipo de cuenta',
        initial='usuario'
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        if commit:
            user.save()
            UserProfile.objects.create(
                user=user,
                ciudad=self.cleaned_data.get('ciudad', ''),
                telefono=self.cleaned_data.get('telefono', ''),
                rol=self.cleaned_data.get('rol', 'usuario'),
            )
        return user


class LoginForm(AuthenticationForm):
    """Login con estilos Bootstrap."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class EditarPerfilForm(forms.ModelForm):
    """Editar datos del perfil."""
    class Meta:
        model = UserProfile
        fields = ['bio', 'telefono', 'foto_perfil', 'ciudad', 'rol']
        widgets = {
            'bio': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'telefono': forms.TextInput(attrs={'class': 'form-control'}),
            'ciudad': forms.TextInput(attrs={'class': 'form-control'}),
            'rol': forms.Select(attrs={'class': 'form-select'}),
        }

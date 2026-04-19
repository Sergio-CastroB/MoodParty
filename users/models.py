from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    """
    Extiende el modelo User de Django con campos adicionales.
    Cada User tiene exactamente un UserProfile (relación OneToOne).
    """
    ROLE_CHOICES = [
        ('usuario', 'Usuario'),
        ('organizador', 'Organizador'),
        ('admin', 'Administrador'),
    ]

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True, verbose_name='Biografía')
    telefono = models.CharField(max_length=20, blank=True, null=True)
    foto_perfil = models.ImageField(upload_to='perfiles/', blank=True, null=True)
    rol = models.CharField(max_length=20, choices=ROLE_CHOICES, default='usuario')
    ciudad = models.CharField(max_length=100, blank=True, null=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Perfil de {self.user.username}"

    class Meta:
        verbose_name = 'Perfil de Usuario'
        verbose_name_plural = 'Perfiles de Usuarios'

from django.db import models
from django.contrib.auth.models import User
from events.models import Event


class Group(models.Model):
    """
    Modelo de Parche (Group).
    Un parche es un grupo de personas que se organizan
    para asistir juntas a un evento específico.
    """
    STATUS_CHOICES = [
        ('activo', 'Activo'),
        ('cerrado', 'Cerrado'),
        ('cancelado', 'Cancelado'),
    ]

    name = models.CharField(max_length=100, verbose_name='Nombre del parche')
    description = models.CharField(
        max_length=250, blank=True, null=True,
        verbose_name='Descripción'
    )
    event = models.ForeignKey(
        Event, on_delete=models.CASCADE,
        related_name='parches', verbose_name='Evento'
    )
    creator = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name='parches_creados', verbose_name='Creador'
    )
    members = models.ManyToManyField(
        User, through='GroupMembership',
        related_name='parches_unidos', blank=True
    )
    max_members = models.PositiveIntegerField(
        null=True, blank=True, verbose_name='Cupo máximo'
    )
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES,
        default='activo', verbose_name='Estado'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} → {self.event.title}"

    def member_count(self):
        return self.groupmembership_set.filter(status='activo').count()

    def is_full(self):
        if self.max_members is None:
            return False
        return self.member_count() >= self.max_members

    def user_is_member(self, user):
        return self.groupmembership_set.filter(user=user, status='activo').exists()

    class Meta:
        verbose_name = 'Parche'
        verbose_name_plural = 'Parches'
        ordering = ['-created_at']


class GroupMembership(models.Model):
    """
    Tabla intermedia entre User y Group.
    Registra el rol y estado de cada miembro en el parche.
    """
    ROLE_CHOICES = [
        ('creador', 'Creador'),
        ('miembro', 'Miembro'),
    ]
    STATUS_CHOICES = [
        ('activo', 'Activo'),
        ('salio', 'Salió'),
        ('expulsado', 'Expulsado'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='miembro')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='activo')
    joined_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'group')
        verbose_name = 'Membresía de Parche'
        verbose_name_plural = 'Membresías de Parches'

    def __str__(self):
        return f"{self.user.username} en {self.group.name} ({self.role})"

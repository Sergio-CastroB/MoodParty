from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone


class Event(models.Model):
    """
    Modelo principal de eventos.
    Un evento tiene un creador (User), título, descripción,
    ubicación geográfica, fecha, mood (ambiente) y estado.
    """
    MOOD_CHOICES = [
        ('fiesta', '🎉 Fiesta'),
        ('concierto', '🎵 Concierto'),
        ('bar', '🍻 Bar'),
        ('festival', '🎪 Festival'),
        ('deportivo', '⚽ Deportivo'),
        ('cultural', '🎭 Cultural'),
        ('otro', '✨ Otro'),
    ]

    STATUS_CHOICES = [
        ('activo', 'Activo'),
        ('cancelado', 'Cancelado'),
        ('finalizado', 'Finalizado'),
    ]

    title = models.CharField(max_length=150, verbose_name='Título del evento')
    description = models.TextField(verbose_name='Descripción')
    location = models.CharField(max_length=200, verbose_name='Ubicación / Dirección')
    latitude = models.DecimalField(
        max_digits=10, decimal_places=8,
        null=True, blank=True, verbose_name='Latitud'
    )
    longitude = models.DecimalField(
        max_digits=11, decimal_places=8,
        null=True, blank=True, verbose_name='Longitud'
    )
    date = models.DateTimeField(verbose_name='Fecha y hora del evento')
    mood = models.CharField(
        max_length=20, choices=MOOD_CHOICES,
        default='otro', verbose_name='Ambiente'
    )
    max_capacity = models.PositiveIntegerField(
        null=True, blank=True, verbose_name='Cupo máximo'
    )
    image = models.ImageField(
        upload_to='eventos/', blank=True, null=True,
        verbose_name='Imagen del evento'
    )
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES,
        default='activo', verbose_name='Estado'
    )
    creator = models.ForeignKey(
        User, on_delete=models.CASCADE,
        related_name='eventos_creados', verbose_name='Creador'
    )
    attendees = models.ManyToManyField(
        User, through='EventAttendance',
        related_name='eventos_asistidos', blank=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} — {self.date.strftime('%d/%m/%Y')}"

    def is_upcoming(self):
        return self.date >= timezone.now()

    def attendee_count(self):
        return self.eventattendance_set.filter(status='confirmado').count()

    class Meta:
        verbose_name = 'Evento'
        verbose_name_plural = 'Eventos'
        ordering = ['date']


class EventAttendance(models.Model):
    """
    Tabla intermedia entre User y Event.
    Registra el estado de asistencia de cada usuario a cada evento.
    """
    STATUS_CHOICES = [
        ('interesado', 'Interesado'),
        ('confirmado', 'Confirmado'),
        ('cancelado', 'Cancelado'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    event = models.ForeignKey(Event, on_delete=models.CASCADE)
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default='interesado'
    )
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'event')
        verbose_name = 'Asistencia a Evento'
        verbose_name_plural = 'Asistencias a Eventos'

    def __str__(self):
        return f"{self.user.username} → {self.event.title} ({self.status})"

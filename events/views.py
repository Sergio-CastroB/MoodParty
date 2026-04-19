from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views import View
from django.utils.decorators import method_decorator
from django.db.models import Q

from .models import Event, EventAttendance
from .forms import EventForm


class EventListView(View):
    """Lista de todos los eventos activos con filtros."""
    template_name = 'events/list.html'

    def get(self, request):
        eventos = Event.objects.filter(status='activo').select_related('creator')

        # Filtro por mood
        mood = request.GET.get('mood', '')
        if mood:
            eventos = eventos.filter(mood=mood)

        # Búsqueda por texto
        q = request.GET.get('q', '')
        if q:
            eventos = eventos.filter(
                Q(title__icontains=q) |
                Q(description__icontains=q) |
                Q(location__icontains=q)
            )

        mood_choices = Event.MOOD_CHOICES
        return render(request, self.template_name, {
            'eventos': eventos,
            'mood_choices': mood_choices,
            'mood_seleccionado': mood,
            'busqueda': q,
        })


class EventDetailView(View):
    """Detalle de un evento con sus parches."""
    template_name = 'events/detail.html'

    def get(self, request, pk):
        evento = get_object_or_404(Event, pk=pk)
        parches = evento.parches.filter(status='activo').prefetch_related('members')

        # Verificar si el usuario ya está inscrito
        asistencia = None
        if request.user.is_authenticated:
            asistencia = EventAttendance.objects.filter(
                user=request.user, event=evento
            ).first()

        return render(request, self.template_name, {
            'evento': evento,
            'parches': parches,
            'asistencia': asistencia,
        })


@method_decorator(login_required, name='dispatch')
class EventCreateView(View):
    """Crear un nuevo evento."""
    template_name = 'events/create.html'

    def get(self, request):
        form = EventForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = EventForm(request.POST, request.FILES)
        if form.is_valid():
            evento = form.save(commit=False)
            evento.creator = request.user
            evento.save()
            messages.success(request, f'¡Evento "{evento.title}" creado exitosamente!')
            return redirect('events:detail', pk=evento.pk)
        return render(request, self.template_name, {'form': form})


@method_decorator(login_required, name='dispatch')
class EventEditView(View):
    """Editar un evento existente (solo el creador)."""
    template_name = 'events/create.html'

    def get(self, request, pk):
        evento = get_object_or_404(Event, pk=pk)
        if evento.creator != request.user:
            messages.error(request, 'No tienes permiso para editar este evento.')
            return redirect('events:detail', pk=pk)
        form = EventForm(instance=evento)
        return render(request, self.template_name, {'form': form, 'editando': True, 'evento': evento})

    def post(self, request, pk):
        evento = get_object_or_404(Event, pk=pk)
        if evento.creator != request.user:
            messages.error(request, 'No tienes permiso para editar este evento.')
            return redirect('events:detail', pk=pk)
        form = EventForm(request.POST, request.FILES, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, 'Evento actualizado correctamente.')
            return redirect('events:detail', pk=evento.pk)
        return render(request, self.template_name, {'form': form, 'editando': True, 'evento': evento})


@method_decorator(login_required, name='dispatch')
class EventDeleteView(View):
    """Eliminar un evento (solo el creador)."""
    def post(self, request, pk):
        evento = get_object_or_404(Event, pk=pk)
        if evento.creator != request.user:
            messages.error(request, 'No tienes permiso para eliminar este evento.')
            return redirect('events:detail', pk=pk)
        titulo = evento.title
        evento.delete()
        messages.success(request, f'Evento "{titulo}" eliminado.')
        return redirect('events:list')


@method_decorator(login_required, name='dispatch')
class ToggleAttendanceView(View):
    """Marcar / desmarcar asistencia a un evento."""
    def post(self, request, pk):
        evento = get_object_or_404(Event, pk=pk)
        asistencia, created = EventAttendance.objects.get_or_create(
            user=request.user, event=evento,
            defaults={'status': 'interesado'}
        )
        if not created:
            # Alternar entre interesado y cancelado
            if asistencia.status == 'cancelado':
                asistencia.status = 'interesado'
                asistencia.save()
                messages.success(request, '¡Ahora estás interesado en este evento!')
            else:
                asistencia.status = 'cancelado'
                asistencia.save()
                messages.info(request, 'Has cancelado tu asistencia al evento.')
        else:
            messages.success(request, '¡Te has inscrito al evento!')
        return redirect('events:detail', pk=pk)

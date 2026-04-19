from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views import View
from django.utils.decorators import method_decorator

from .models import Group, GroupMembership
from .forms import GroupForm
from events.models import Event


@method_decorator(login_required, name='dispatch')
class GroupCreateView(View):
    """Crear un nuevo parche asociado a un evento."""
    template_name = 'groups/create.html'

    def get(self, request, event_pk):
        evento = get_object_or_404(Event, pk=event_pk, status='activo')
        form = GroupForm()
        return render(request, self.template_name, {'form': form, 'evento': evento})

    def post(self, request, event_pk):
        evento = get_object_or_404(Event, pk=event_pk, status='activo')
        form = GroupForm(request.POST)
        if form.is_valid():
            parche = form.save(commit=False)
            parche.event = evento
            parche.creator = request.user
            parche.save()
            # El creador entra automáticamente como miembro con rol 'creador'
            GroupMembership.objects.create(
                user=request.user,
                group=parche,
                role='creador',
                status='activo'
            )
            messages.success(request, f'¡Parche "{parche.name}" creado! Ya eres el primero en unirte.')
            return redirect('events:detail', pk=evento.pk)
        return render(request, self.template_name, {'form': form, 'evento': evento})


@method_decorator(login_required, name='dispatch')
class GroupDetailView(View):
    """Detalle de un parche con sus miembros."""
    template_name = 'groups/detail.html'

    def get(self, request, pk):
        parche = get_object_or_404(Group, pk=pk)
        memberships = parche.groupmembership_set.filter(
            status='activo'
        ).select_related('user')
        user_membership = parche.groupmembership_set.filter(
            user=request.user, status='activo'
        ).first() if request.user.is_authenticated else None

        return render(request, self.template_name, {
            'parche': parche,
            'memberships': memberships,
            'user_membership': user_membership,
        })


@method_decorator(login_required, name='dispatch')
class JoinGroupView(View):
    """Unirse a un parche."""
    def post(self, request, pk):
        parche = get_object_or_404(Group, pk=pk, status='activo')

        # Verificar si ya es miembro activo
        existing = GroupMembership.objects.filter(user=request.user, group=parche).first()
        if existing:
            if existing.status == 'activo':
                messages.warning(request, 'Ya eres miembro de este parche.')
            else:
                existing.status = 'activo'
                existing.save()
                messages.success(request, f'¡Te has vuelto a unir al parche "{parche.name}"!')
            return redirect('groups:detail', pk=pk)

        # Verificar cupo
        if parche.is_full():
            messages.error(request, 'Este parche ya está lleno. ¡Busca otro o crea el tuyo!')
            return redirect('events:detail', pk=parche.event.pk)

        GroupMembership.objects.create(
            user=request.user,
            group=parche,
            role='miembro',
            status='activo'
        )
        messages.success(request, f'¡Te uniste al parche "{parche.name}"! 🎉')
        return redirect('groups:detail', pk=pk)


@method_decorator(login_required, name='dispatch')
class LeaveGroupView(View):
    """Salir de un parche."""
    def post(self, request, pk):
        parche = get_object_or_404(Group, pk=pk)
        membership = get_object_or_404(GroupMembership, user=request.user, group=parche)

        if membership.role == 'creador':
            messages.error(request, 'Eres el creador del parche. No puedes salir sin eliminarlo.')
            return redirect('groups:detail', pk=pk)

        membership.status = 'salio'
        membership.save()
        messages.info(request, f'Has salido del parche "{parche.name}".')
        return redirect('events:detail', pk=parche.event.pk)


@method_decorator(login_required, name='dispatch')
class GroupDeleteView(View):
    """Eliminar un parche (solo el creador)."""
    def post(self, request, pk):
        parche = get_object_or_404(Group, pk=pk)
        if parche.creator != request.user:
            messages.error(request, 'Solo el creador puede eliminar el parche.')
            return redirect('groups:detail', pk=pk)
        event_pk = parche.event.pk
        nombre = parche.name
        parche.delete()
        messages.success(request, f'Parche "{nombre}" eliminado.')
        return redirect('events:detail', pk=event_pk)


class GroupListView(View):
    """Lista de todos los parches activos."""
    template_name = 'groups/list.html'

    def get(self, request):
        parches = Group.objects.filter(status='activo').select_related('event', 'creator')
        return render(request, self.template_name, {'parches': parches})

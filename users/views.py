from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views import View
from django.utils.decorators import method_decorator

from .forms import RegistroForm, LoginForm, EditarPerfilForm
from .models import UserProfile


class RegistroView(View):
    """Vista de registro de nuevos usuarios."""
    template_name = 'users/registro.html'

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('events:list')
        form = RegistroForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'¡Bienvenido a MoodParty, {user.first_name}!')
            return redirect('events:list')
        return render(request, self.template_name, {'form': form})


class LoginView(View):
    """Vista de inicio de sesión."""
    template_name = 'users/login.html'

    def get(self, request):
        if request.user.is_authenticated:
            return redirect('events:list')
        form = LoginForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'¡Hola de nuevo, {user.first_name or user.username}!')
            next_url = request.GET.get('next', 'events:list')
            return redirect(next_url)
        return render(request, self.template_name, {'form': form})


class LogoutView(View):
    """Vista de cierre de sesión."""
    def post(self, request):
        logout(request)
        messages.info(request, '¡Hasta luego! Sesión cerrada correctamente.')
        return redirect('users:login')


@method_decorator(login_required, name='dispatch')
class PerfilView(View):
    """Vista del perfil del usuario autenticado."""
    template_name = 'users/perfil.html'

    def get(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        eventos_creados = request.user.eventos_creados.all()
        parches_creados = request.user.parches_creados.all()
        return render(request, self.template_name, {
            'profile': profile,
            'eventos_creados': eventos_creados,
            'parches_creados': parches_creados,
        })


@method_decorator(login_required, name='dispatch')
class EditarPerfilView(View):
    """Vista para editar el perfil."""
    template_name = 'users/editar_perfil.html'

    def get(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        form = EditarPerfilForm(instance=profile)
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        profile, created = UserProfile.objects.get_or_create(user=request.user)
        form = EditarPerfilForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Perfil actualizado correctamente.')
            return redirect('users:perfil')
        return render(request, self.template_name, {'form': form})

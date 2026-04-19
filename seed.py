"""
Script para cargar datos de prueba en MoodParty.
Ejecútalo con:  python seed.py

Debe estar en la carpeta raíz del proyecto (junto a manage.py).
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moodparty.settings')
django.setup()

from django.contrib.auth.models import User
from users.models import UserProfile
from events.models import Event
from groups.models import Group, GroupMembership
from django.utils import timezone
from datetime import timedelta

print("🌱 Cargando datos de prueba para MoodParty...")

# Crear superusuario admin
if not User.objects.filter(username='admin').exists():
    admin = User.objects.create_superuser('admin', 'admin@moodparty.co', 'admin1234')
    UserProfile.objects.create(user=admin, rol='admin', ciudad='Bogotá')
    print("✅ Superusuario admin creado (pass: admin1234)")

# Crear usuarios de prueba
users_data = [
    ('sergio', 'Sergio', 'Castro', 'sergio@mail.co', 'organizador', 'Bogotá'),
    ('andres', 'Andrés', 'Marín', 'andres@mail.co', 'organizador', 'Medellín'),
    ('kumar', 'Kumar', 'Pérez', 'kumar@mail.co', 'usuario', 'Cali'),
]

created_users = []
for username, first, last, email, rol, ciudad in users_data:
    if not User.objects.filter(username=username).exists():
        u = User.objects.create_user(username, email, 'pass1234', first_name=first, last_name=last)
        UserProfile.objects.create(user=u, rol=rol, ciudad=ciudad)
        print(f"✅ Usuario {username} creado")
    created_users.append(User.objects.get(username=username))

# Crear eventos
events_data = [
    {
        'title': 'Noche Electrónica en Usaquén',
        'description': 'La mejor noche de música electrónica de Bogotá. DJs internacionales y ambiente increíble.',
        'location': 'Bar Armando, Usaquén, Bogotá',
        'mood': 'fiesta',
        'days_from_now': 5,
        'capacity': 200,
        'creator': created_users[0],
    },
    {
        'title': 'Concierto de Rock Bogotano',
        'description': 'Bandas locales tocando sus mejores canciones. Entrada libre.',
        'location': 'Teatro Jorge Eliécer Gaitán, Bogotá',
        'mood': 'concierto',
        'days_from_now': 10,
        'capacity': 500,
        'creator': created_users[1],
    },
    {
        'title': 'Festival de Salsa en el Parque',
        'description': 'Salsa, cumbia y vallenato al aire libre. Trae a tu familia y amigos.',
        'location': 'Parque El Tunal, Bogotá',
        'mood': 'festival',
        'days_from_now': 15,
        'capacity': None,
        'creator': created_users[0],
    },
    {
        'title': 'Happy Hour — Cerveza Artesanal',
        'description': 'Las mejores cervezas artesanales del país. 2x1 de 5pm a 8pm.',
        'location': 'Bogotá Beer Company, Chapinero',
        'mood': 'bar',
        'days_from_now': 3,
        'capacity': 80,
        'creator': created_users[2],
    },
]

created_events = []
for ed in events_data:
    if not Event.objects.filter(title=ed['title']).exists():
        ev = Event.objects.create(
            title=ed['title'],
            description=ed['description'],
            location=ed['location'],
            mood=ed['mood'],
            date=timezone.now() + timedelta(days=ed['days_from_now']),
            max_capacity=ed['capacity'],
            creator=ed['creator'],
            status='activo',
        )
        print(f"✅ Evento '{ev.title}' creado")
    created_events.append(Event.objects.get(title=ed['title']))

# Crear parches
if created_events and not Group.objects.filter(name='Los Parceros de la 80').exists():
    parche = Group.objects.create(
        name='Los Parceros de la 80',
        description='Grupo de amigos que vamos juntos a la rumba. ¡Entre más seamos mejor!',
        event=created_events[0],
        creator=created_users[1],
        max_members=8,
        status='activo',
    )
    # Agregar miembros
    GroupMembership.objects.create(user=created_users[1], group=parche, role='creador')
    GroupMembership.objects.create(user=created_users[2], group=parche, role='miembro')
    print(f"✅ Parche '{parche.name}' creado con 2 miembros")

print("\n🎉 ¡Datos de prueba cargados exitosamente!")
print("\n📋 Credenciales disponibles:")
print("   Admin:   admin / admin1234  →  /admin/")
print("   Sergio:  sergio / pass1234")
print("   Andrés:  andres / pass1234")
print("   Kumar:   kumar / pass1234")
print("\n🚀 Corre el servidor: python manage.py runserver")

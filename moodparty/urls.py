from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('events:list'), name='home'),
    path('users/', include('users.urls', namespace='users')),
    path('events/', include('events.urls', namespace='events')),
    path('groups/', include('groups.urls', namespace='groups')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

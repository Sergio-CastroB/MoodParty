from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.EventListView.as_view(), name='list'),
    path('crear/', views.EventCreateView.as_view(), name='create'),
    path('<int:pk>/', views.EventDetailView.as_view(), name='detail'),
    path('<int:pk>/editar/', views.EventEditView.as_view(), name='edit'),
    path('<int:pk>/eliminar/', views.EventDeleteView.as_view(), name='delete'),
    path('<int:pk>/asistir/', views.ToggleAttendanceView.as_view(), name='toggle_attendance'),
]

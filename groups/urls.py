from django.urls import path
from . import views

app_name = 'groups'

urlpatterns = [
    path('', views.GroupListView.as_view(), name='list'),
    path('crear/<int:event_pk>/', views.GroupCreateView.as_view(), name='create'),
    path('<int:pk>/', views.GroupDetailView.as_view(), name='detail'),
    path('<int:pk>/unirse/', views.JoinGroupView.as_view(), name='join'),
    path('<int:pk>/salir/', views.LeaveGroupView.as_view(), name='leave'),
    path('<int:pk>/eliminar/', views.GroupDeleteView.as_view(), name='delete'),
]

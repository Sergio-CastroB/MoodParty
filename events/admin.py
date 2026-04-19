from django.contrib import admin
from .models import Event, EventAttendance


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'mood', 'date', 'location', 'creator', 'status']
    list_filter = ['mood', 'status']
    search_fields = ['title', 'location', 'creator__username']
    date_hierarchy = 'date'


@admin.register(EventAttendance)
class EventAttendanceAdmin(admin.ModelAdmin):
    list_display = ['user', 'event', 'status', 'registered_at']
    list_filter = ['status']

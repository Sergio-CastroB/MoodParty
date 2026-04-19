from django.contrib import admin
from .models import Group, GroupMembership


@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ['name', 'event', 'creator', 'member_count', 'status', 'created_at']
    list_filter = ['status']
    search_fields = ['name', 'event__title', 'creator__username']


@admin.register(GroupMembership)
class GroupMembershipAdmin(admin.ModelAdmin):
    list_display = ['user', 'group', 'role', 'status', 'joined_at']
    list_filter = ['role', 'status']

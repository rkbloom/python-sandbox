from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['name', 'user', 'age', 'created_at']
    list_filter = ['created_at', 'age']
    search_fields = ['name', 'user__username', 'user__email']
    ordering = ['-created_at']
    date_hierarchy = 'created_at'
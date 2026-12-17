from django.contrib import admin

# Register your models here.
from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'due_date', 'completed', 'created_at')
    list_filter = ('completed', 'due_date')
    search_fields = ('title', 'description')
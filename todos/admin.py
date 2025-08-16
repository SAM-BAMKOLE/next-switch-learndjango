from django.contrib import admin
from .models import *

# Register your models here.


class TodoAdmin(admin.ModelAdmin):
    list_display = ["title", "completed", "created_at", "updated_at"]
    list_filter = ["completed"]
    search_fields = ["title", "description"]


admin.site.register(Todo, TodoAdmin)

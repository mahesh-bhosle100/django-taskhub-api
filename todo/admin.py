from django.contrib import admin

from .models import Category, Tag, Task


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    search_fields = ("name",)


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "user", "priority", "completed", "is_deleted", "created_at", "updated_at")
    list_filter = ("priority", "completed", "is_deleted", "category")
    search_fields = ("title", "description", "user__username")

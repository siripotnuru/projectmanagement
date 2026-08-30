from django.contrib import admin

from .models import Project, Task, TaskComment


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "owner",
        "created_at",
    )

    search_fields = (
        "name",
        "description",
    )

    filter_horizontal = (
        "members",
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):

    list_display = (
        "title",
        "project",
        "assigned_to",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "project",
    )

    search_fields = (
        "title",
        "description",
    )


@admin.register(TaskComment)
class TaskCommentAdmin(admin.ModelAdmin):

    list_display = (
        "task",
        "author",
        "created_at",
    )

    search_fields = (
        "content",
    )
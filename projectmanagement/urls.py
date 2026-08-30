from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views

from projects.views import (
    dashboard,
    create_project,
    create_task,
    update_task_status,
    add_task_comment,
)


urlpatterns = [
    path("admin/", admin.site.urls),

    path("", dashboard, name="dashboard"),

    path(
        "accounts/login/",
        auth_views.LoginView.as_view(
            template_name="registration/login.html"
        ),
        name="login",
    ),

    path(
        "accounts/logout/",
        auth_views.LogoutView.as_view(),
        name="logout",
    ),

    path(
        "create-project/",
        create_project,
        name="create_project",
    ),

    path(
        "project/<int:project_id>/create-task/",
        create_task,
        name="create_task",
    ),

    path(
        "task/<int:task_id>/status/",
        update_task_status,
        name="update_task_status",
    ),

    path(
        "task/<int:task_id>/comment/",
        add_task_comment,
        name="add_task_comment",
    ),
]
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404

from .models import Project, Task, TaskComment


@login_required
def dashboard(request):

    projects = (
        Project.objects.filter(members=request.user)
        | Project.objects.filter(owner=request.user)
    )

    projects = projects.distinct().order_by("-created_at")

    return render(
        request,
        "projects/dashboard.html",
        {
            "projects": projects
        }
    )


@login_required
def create_project(request):

    if request.method == "POST":

        name = request.POST.get("name", "").strip()

        description = request.POST.get(
            "description",
            ""
        ).strip()

        if name:

            project = Project.objects.create(
                name=name,
                description=description,
                owner=request.user
            )

            project.members.add(request.user)

    return redirect("dashboard")


@login_required
def create_task(request, project_id):

    project = get_object_or_404(
        Project,
        id=project_id
    )

    if request.method == "POST":

        title = request.POST.get(
            "title",
            ""
        ).strip()

        description = request.POST.get(
            "description",
            ""
        ).strip()

        assigned_to_id = request.POST.get(
            "assigned_to"
        )

        assigned_user = request.user

        if assigned_to_id:

            assigned_user = get_object_or_404(
                User,
                id=assigned_to_id
            )

        if title:

            Task.objects.create(
                project=project,
                title=title,
                description=description,
                assigned_to=assigned_user
            )

    return redirect("dashboard")


@login_required
def update_task_status(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id
    )

    if request.method == "POST":

        status = request.POST.get(
            "status"
        )

        valid_statuses = [
            "todo",
            "in_progress",
            "done"
        ]

        if status in valid_statuses:

            task.status = status

            task.save()

    return redirect("dashboard")


@login_required
def add_task_comment(request, task_id):

    task = get_object_or_404(
        Task,
        id=task_id
    )

    if request.method == "POST":

        content = request.POST.get(
            "content",
            ""
        ).strip()

        if content:

            TaskComment.objects.create(
                task=task,
                author=request.user,
                content=content
            )

    return redirect("dashboard")
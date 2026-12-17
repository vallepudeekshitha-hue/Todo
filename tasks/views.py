from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods, require_POST

from .forms import TaskForm
from .models import Task


def _render_task_board(request, form, editing_task=None):
    all_tasks = Task.objects.all()
    search_query = request.GET.get("q", "").strip()
    active_filter = request.GET.get("status", "all")
    if active_filter not in {"all", "active", "completed"}:
        active_filter = "all"

    tasks = all_tasks
    if search_query:
        tasks = tasks.filter(
            Q(title__icontains=search_query)
            | Q(description__icontains=search_query)
        )
    if active_filter == "active":
        tasks = tasks.filter(completed=False)
    elif active_filter == "completed":
        tasks = tasks.filter(completed=True)

    return render(
        request,
        "tasks/task_list.html",
        {
            "form": form,
            "tasks": tasks.order_by("completed", "due_date", "-created_at"),
            "editing_task": editing_task,
            "search_query": search_query,
            "active_filter": active_filter,
            "total_count": all_tasks.count(),
            "active_count": all_tasks.filter(completed=False).count(),
            "completed_count": all_tasks.filter(completed=True).count(),
        },
    )


@require_http_methods(["GET", "POST"])
def task_list(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Your task was created.")
            return redirect("tasks:list")
    else:
        form = TaskForm()

    return _render_task_board(request, form)


@require_http_methods(["GET", "POST"])
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your changes were saved.")
        return redirect("tasks:list")

    return _render_task_board(request, form, editing_task=task)


@require_POST
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save(update_fields=["completed"])
    return redirect("tasks:list")


@require_POST
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    messages.success(request, "The task was deleted.")
    return redirect("tasks:list")

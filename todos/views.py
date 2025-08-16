from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.contrib.auth.decorators import login_required


# Create your views here.


def index(request):
    return render(request, "index.html")


@login_required
def todo(request):
    todos = Todo.objects.filter(creator=request.user)
    completed_todos = todos.filter(completed=True)
    uncompleted_todos = todos.filter(completed=False)
    context = {
        "completed_todos": completed_todos,
        "uncompleted_todos": uncompleted_todos,
    }

    return render(request, "todo.html", context)


@login_required
def create_todo(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")

        Todo.objects.create(title=title, description=description, creator=request.user)
        return redirect("todos")
    return render(request, "create.html")


@login_required
def update_todo(request, id):
    todo = get_object_or_404(Todo, id=id, creator=request.user)
    if request.method == "POST":
        todo.title = request.POST.get("title")
        todo.description = request.POST.get("description")
        todo.completed = True if request.POST.get("completed") else False
        todo.save()
        return redirect("todos")
    return render(request, "update.html", {"todo": todo})


@login_required
def delete_todo(request, id):
    todo = get_object_or_404(Todo, id=id, creator=request.user)
    if request.method == "POST":
        todo.delete()

    return redirect("todos")

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SignUpForm, TaskForm
from .models import Task


def home(request):
    return render(request, 'tasks/home.html')


def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Cuenta creada correctamente.')
            return redirect('tasks:tasks_pending')
    else:
        form = SignUpForm()
    return render(request, 'tasks/signup.html', {'form': form})


@login_required
def tasks_pending(request):
    tasks = Task.objects.filter(user=request.user, completed=False)
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'titulo': 'Tareas pendientes',
    })


@login_required
def tasks_completed(request):
    tasks = Task.objects.filter(user=request.user, completed=True)
    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'titulo': 'Tareas completadas',
    })


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Tarea creada correctamente.')
            return redirect('tasks:tasks_pending')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {'form': form, 'titulo': 'Crear tarea'})


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    return render(request, 'tasks/task_detail.html', {'task': task})


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tarea actualizada correctamente.')
            return redirect('tasks:task_detail', pk=task.pk)
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {'form': form, 'titulo': 'Editar tarea'})


@login_required
def task_complete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.completed = True
        task.save()
        messages.success(request, 'Tarea marcada como completada.')
    return redirect('tasks:tasks_completed')


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Tarea eliminada correctamente.')
        return redirect('tasks:tasks_pending')
    return render(request, 'tasks/task_confirm_delete.html', {'task': task})

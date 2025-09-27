from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Task


def signup_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
            return redirect('signup')
        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect('signup')

        user = User.objects.create_user(username=username, email=email, password=password)
        user.save()
        messages.success(request, "Account created successfully! Please log in.")
        return redirect('login')

    return render(request, 'signup.html')


# ---------- Login ----------
def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')   # ✅ match login form
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('todo')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


# ---------- Logout ----------
def logout_view(request):
    logout(request)
    return redirect('login')


# ---------- ToDo Dashboard ----------
@login_required
def todo_view(request):
    tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'todo.html', {'tasks': tasks})


# ---------- Add Task ----------
@login_required
def add_task_view(request):
    if request.method == 'POST':
        text = request.POST.get('text')  # ✅ matches <input name="text">
        if text and text.strip():
            Task.objects.create(user=request.user, text=text.strip())
            messages.success(request, "Task added successfully!")
    return redirect('todo')


# ---------- Update Task ----------
@login_required
def update_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == 'POST':
        if 'cancel' in request.POST:   # ✅ Cancel button
            return redirect('todo')

        text = request.POST.get('text')
        if text and text.strip():
            task.text = text.strip()
            task.save()
            messages.success(request, "Task updated successfully")
        return redirect('todo')

    return render(request, 'update.html', {'task': task})


# ---------- Delete Task ----------
@login_required
def delete_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, "Task deleted successfully")
    return redirect('todo')
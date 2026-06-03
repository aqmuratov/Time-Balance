from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import date
from .models import Task, Habit, HabitLog, Category
from .forms import TaskForm, HabitForm, HabitLogForm, CategoryForm
from .utils import get_streak, get_weekly_stats, get_completion_rate


@login_required
def dashboard(request):
    today = date.today()

    # Задачи пользователя (незавершённые)
    tasks = Task.objects.filter(
        user=request.user,
        is_completed=False
    ).order_by('due_date', '-priority')

    # Привычки пользователя
    habits = Habit.objects.filter(user=request.user, is_active=True)

    # Для каждой привычки считаем streak и статус на сегодня
    habits_data = []
    for habit in habits:
        today_log = HabitLog.objects.filter(
            habit=habit, date=today
        ).first()

        habits_data.append({
            'habit': habit,
            'streak': get_streak(habit),
            'today_done': today_log.completed if today_log else False,
            'today_minutes': today_log.minutes_spent if today_log else 0,
        })

    # Общая статистика
    total_tasks = Task.objects.filter(user=request.user).count()
    completed_tasks = Task.objects.filter(
        user=request.user, is_completed=True
    ).count()

    context = {
        'tasks': tasks,
        'habits_data': habits_data,
        'today': today,
        'total_tasks': total_tasks,
        'completed_tasks': completed_tasks,
    }
    return render(request, 'tasks/dashboard.html', context)


# ==================== ЗАДАЧИ ====================

@login_required
def task_list(request):
    # Фильтрация по статусу
    status = request.GET.get('status', 'active')

    if status == 'completed':
        tasks = Task.objects.filter(user=request.user, is_completed=True)
    else:
        tasks = Task.objects.filter(user=request.user, is_completed=False)

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'status': status
    })


@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.user, request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            messages.success(request, 'Задача успешно добавлена!')
            return redirect('task_list')
    else:
        form = TaskForm(request.user)

    return render(request, 'tasks/task_form.html', {
        'form': form,
        'title': 'Новая задача'
    })


@login_required
def task_complete(request, pk):
    """Отметить задачу как выполненную"""
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.is_completed = True
    task.completed_at = timezone.now()
    task.save()
    messages.success(request, f'«{task.title}» выполнено! ✅')
    return redirect('task_list')


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    task.delete()
    messages.info(request, 'Задача удалена.')
    return redirect('task_list')


# ==================== ПРИВЫЧКИ ====================

@login_required
def habit_list(request):
    habits = Habit.objects.filter(user=request.user, is_active=True)
    habits_data = []

    for habit in habits:
        habits_data.append({
            'habit': habit,
            'streak': get_streak(habit),
            'weekly': get_weekly_stats(habit),
            'rate': get_completion_rate(habit),
        })

    return render(request, 'tasks/habit_list.html', {'habits_data': habits_data})


@login_required
def habit_create(request):
    if request.method == 'POST':
        form = HabitForm(request.user, request.POST)
        if form.is_valid():
            habit = form.save(commit=False)
            habit.user = request.user
            habit.save()
            messages.success(request, 'Привычка добавлена!')
            return redirect('habit_list')
    else:
        form = HabitForm(request.user)

    return render(request, 'tasks/habit_form.html', {
        'form': form,
        'title': 'Новая привычка'
    })


@login_required
def habit_log(request, pk):
    """Отметить привычку выполненной сегодня"""
    habit = get_object_or_404(Habit, pk=pk, user=request.user)
    today = date.today()

    # Ищем или создаём запись на сегодня
    log, created = HabitLog.objects.get_or_create(
        habit=habit,
        date=today,
        defaults={'completed': False}
    )

    if request.method == 'POST':
        form = HabitLogForm(request.POST, instance=log)
        if form.is_valid():
            log = form.save(commit=False)
            log.completed = True  # Отмечаем как выполненную
            log.save()
            streak = get_streak(habit)
            messages.success(
                request,
                f'«{habit.name}» выполнено! 🔥 Streak: {streak} дней'
            )
            return redirect('dashboard')
    else:
        form = HabitLogForm(instance=log)

    return render(request, 'tasks/habit_log.html', {
        'form': form,
        'habit': habit,
        'today': today
    })
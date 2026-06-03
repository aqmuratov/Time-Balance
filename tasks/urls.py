from django.urls import path
from . import views

urlpatterns = [
    # Главная страница
    path('', views.dashboard, name='dashboard'),

    # Задачи
    path('tasks/', views.task_list, name='task_list'),
    path('tasks/new/', views.task_create, name='task_create'),
    path('tasks/<int:pk>/complete/', views.task_complete, name='task_complete'),
    path('tasks/<int:pk>/delete/', views.task_delete, name='task_delete'),

    # Привычки
    path('habits/', views.habit_list, name='habit_list'),
    path('habits/new/', views.habit_create, name='habit_create'),
    path('habits/<int:pk>/log/', views.habit_log, name='habit_log'),
]
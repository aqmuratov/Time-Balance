from django.db import models
from django.contrib.auth.models import User

class Category(models.Model):
    """ kategoriyasi: Salomatlik, O'qish, Sport..."""
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, default='📌')
    color = models.CharField(max_length=7, default='#6366f1')  # HEX rang
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


class Habit(models.Model):
    """Kundalik odat: Kitob o'qish, Sport, Suv ichish..."""
    FREQUENCY_CHOICES = [
        ('daily', 'Har kuni'),
        ('weekly', 'Har hafta'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    frequency = models.CharField(max_length=10, choices=FREQUENCY_CHOICES, default='daily')
    target_minutes = models.PositiveIntegerField(default=30)  # Maqsad: necha daqiqa
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class HabitLog(models.Model):
    """Odat bajarildi deb belgilash"""
    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name='logs')
    date = models.DateField()
    minutes_spent = models.PositiveIntegerField(default=0)
    note = models.TextField(blank=True)
    completed = models.BooleanField(default=False)

    class Meta:
        unique_together = ['habit', 'date']  # Bir kunda bir marta

    def __str__(self):
        return f"{self.habit.name} - {self.date}"


class Task(models.Model):
    """Bir martalik vazifa"""
    PRIORITY_CHOICES = [
        ('low', 'Past'),
        ('medium', 'O\'rta'),
        ('high', 'Yuqori'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='medium')
    due_date = models.DateField(null=True, blank=True)
    is_completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
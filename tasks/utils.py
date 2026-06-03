from datetime import date, timedelta
from .models import HabitLog

def get_streak(habit):
    """Подсчёт streak — сколько дней подряд выполнена привычка"""
    today = date.today()
    streak = 0
    current_date = today

    while True:
        # Ищем запись за текущую дату
        log = HabitLog.objects.filter(
            habit=habit,
            date=current_date,
            completed=True
        ).first()

        if log:
            streak += 1
            current_date -= timedelta(days=1)  # Идём на день назад
        else:
            break

    return streak


def get_weekly_stats(habit):
    """Статистика за последние 7 дней"""
    today = date.today()
    stats = []

    for i in range(6, -1, -1):
        day = today - timedelta(days=i)
        log = HabitLog.objects.filter(habit=habit, date=day).first()
        stats.append({
            'date': day,
            'completed': log.completed if log else False,
            'minutes': log.minutes_spent if log else 0,
        })

    return stats


def get_completion_rate(habit, days=30):
    """Процент выполнения за последние N дней"""
    today = date.today()
    start_date = today - timedelta(days=days)

    total = days
    completed = HabitLog.objects.filter(
        habit=habit,
        date__gte=start_date,
        completed=True
    ).count()

    return round((completed / total) * 100, 1)
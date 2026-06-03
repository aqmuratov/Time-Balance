from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse

# Временная заглушка для главной страницы
def dashboard(request):
    return HttpResponse(f'<h2>Добро пожаловать, {request.user.username}! 🎉 Dashboard скоро будет готов.</h2>')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('dashboard/', dashboard, name='dashboard'),  # Временная страница
]
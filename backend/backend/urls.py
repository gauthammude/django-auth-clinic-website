from django.contrib import admin
from django.urls import path
from backend.views import login_view, dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', login_view, name='login'),      # ROOT → LOGIN
    path('dashboard/', dashboard, name='dashboard'),
]

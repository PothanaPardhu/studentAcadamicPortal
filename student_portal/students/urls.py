# students/urls.py
from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('', views.index, name='index'),            # root
    path('home/', views.home, name='home'),         # optional alias
    path('about/', views.about, name='about'),
    path('marks/', views.marks, name='marks'),
    path('details/', views.details, name='details'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('register/', views.register, name='register'),
]

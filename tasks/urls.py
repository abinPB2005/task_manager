from django.urls import path
from .views import task_list
from .views import *

urlpatterns = [
    path('api/tasks/',api_task_list,name='api_task_list'),
    path('api/tasks/create/',api_create_task,name='api_create_task'),
    path('',task_list,name='task_list'),
    path('create/',create_task,name='create_task'),
    path('update/',update_task,name='update_task'),
    path('delete/<int:task_id>/',delete_task,name='delete_task'),


    path('register/',register,name='register'),
    path('login/',user_login,name='user_login'),
    path('logout/',user_logout,name='user_logout'),
    path('dashboard/',dashboard,name='dashboard'),
    path('complete/<int:task_id>/',complete_task,name='complete_task'),





]
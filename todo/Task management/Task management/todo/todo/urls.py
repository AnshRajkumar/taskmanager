from django.urls import path
from django.contrib import admin
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('admin/', admin.site.urls),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    # Main ToDo Page
    path('todo/', views.todo_view, name='todo'),

    # Task actions
    path('add_task/', views.add_task_view, name='add_task'),
    path('delete_task/<int:task_id>/', views.delete_task_view, name='delete_task'),

    # Update workflow
    path('update_task/<int:task_id>/', views.update_task_view, name='update_task'),
]

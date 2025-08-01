from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),  # index page = home
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('about/', views.about, name='about'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Calendar URLs
    path('calendar/', views.calendar_view, name='calendar_view'),
    path('calendar/data/', views.task_calendar_data, name='task_calendar_data'),

    # Task management URLs
    path('edit-task/<int:task_id>/', views.edit_task, name='edit_task'),
    path('delete-task/<int:task_id>/', views.delete_task, name='delete_task'),
    path('edit-task-list/', views.edit_task_list, name='edit_task_list'),
    path('download-report/', views.download_report, name='download_report'),
    path('task-management/', views.task_management_view, name='task_management'),

    # Assign tasks and teams
    path('assign_task/<int:task_id>/', views.assign_task, name='assign_task'),
    path('my-tasks/', views.my_tasks, name='my_tasks'),
    path('create-task/', views.create_task, name='create_task'),
    path('create-task-with-members/', views.create_task_multi, name='create_task_with_members'),
    path('create-team/', views.create_team, name='create_team'),
    path('assign-team-task/<int:task_id>/', views.assign_team_to_task, name='assign_team_to_task'),

    # User profile
    path('profile/', views.user_profile, name='user_profile'),
]

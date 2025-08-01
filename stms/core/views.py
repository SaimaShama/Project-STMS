from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Task
from django.contrib.auth.decorators import login_required  # ✅ এই লাইনটি যোগ করো
from datetime import datetime
from django.http import JsonResponse

# Index page
def index(request):
    has_pending = False
    if request.user.is_authenticated:
        has_pending = Task.objects.filter(assigned_to=request.user, status='pending').exists()
    
    return render(request, 'index.html', {'has_pending': has_pending})


# Register
def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, 'Passwords do not match')
            return render(request, 'register.html')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exists')
            return render(request, 'register.html')

        user = User.objects.create_user(username=name, email=email, password=password1)
        user.save()
        messages.success(request, 'Account created successfully! Please login.')
        return redirect('login')

    return render(request, 'register.html')

# Login
def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('username')  # এখান থেকে email নিচ্ছি
        password = request.POST.get('password')

        try:
            user_obj = User.objects.get(email=email)  # email দিয়ে user খুঁজছি
            user = authenticate(request, username=user_obj.username, password=password)  # আসল username দিয়ে authenticate

            if user is not None:
                login(request, user)
                return redirect('dashboard')
            else:
                messages.error(request, 'Invalid email or password')
        except User.DoesNotExist:
            messages.error(request, 'No user found with this email')

    return render(request, 'login.html')

# Logout
def logout_view(request):
    logout(request)
    return redirect('index')

# About page
def about(request):
    return render(request, 'about.html')

# Dashboard
from .models import Task, Team
@login_required
def dashboard(request):
    # only tasks *you* created
    tasks = Task.objects.filter(user=request.user)
    teams = Team.objects.filter(members=request.user)

    context = {
        'tasks': tasks,
        'teams': teams,
        'total_tasks':   tasks.count(),
        'pending_tasks': tasks.filter(status='pending').count(),
        'completed_tasks': tasks.filter(status='completed').count(),
    }
    return render(request, 'dashboard.html', context)


@login_required
def create_task(request):
    if request.method == 'POST':
        title = request.POST.get('task_title')
        description = request.POST.get('task_desc')
        reminder_str = request.POST.get('reminder_time')  # HTML ফর্ম থেকে নেওয়া সময়

        reminder_time = None
        if reminder_str:
            try:
                # HTML input type="datetime-local" এর ফরম্যাট: '2025-07-08T14:30'
                reminder_time = datetime.strptime(reminder_str, '%Y-%m-%dT%H:%M')
            except ValueError:
                messages.error(request, "Invalid reminder time format.")
                return redirect('create_task')

        Task.objects.create(
            user=request.user,
            title=title,
            description=description,
            status='pending',
            reminder_time=reminder_time  # ✅ Save করা হচ্ছে
        )

        messages.success(request, "Task created successfully with reminder.")
        return redirect('task_management')

    return render(request, 'create_task.html')



# Edit task list (shows list with Edit button)
from django.contrib.auth.decorators import login_required
from .models import Task

@login_required
def edit_task_list(request):
    tasks = Task.objects.filter(user=request.user)
    total_tasks = tasks.count()
    pending_tasks = tasks.filter(status='pending').count()
    completed_tasks = tasks.filter(status='completed').count()

    return render(request, 'edit_task_list.html', {
        'tasks': tasks,
        'total_tasks': total_tasks,
        'pending_tasks': pending_tasks,
        'completed_tasks': completed_tasks,
    })

# Default edit_task used in edit_task_list
@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == 'POST':
        task.title = request.POST.get('task_title')
        task.description = request.POST.get('task_desc')
        task.status = request.POST.get('task_status')
        task.save()
        messages.success(request, 'Task updated successfully!')
        return redirect('edit_task_list')

    return render(request, 'edit-task.html', {'task': task})


# Service section edit (renamed to avoid conflict)
@login_required
def edit_task_service(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    if request.method == 'POST':
        task.title = request.POST.get('task_title')
        task.description = request.POST.get('task_desc')
        task.save()
        messages.success(request, "Task updated.")
        return redirect('task_management')
    return render(request, 'edit_task.html', {'task': task})


# Default delete_task used in edit_task_list
@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully.')
        return redirect('dashboard')

    return redirect('dashboard')


# Service section delete (renamed to avoid conflict)
@login_required
def delete_task_service(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    messages.success(request, "Task deleted.")
    return redirect('task_management')





# Delete task
def delete_task(request, task_id):
    if not request.user.is_authenticated:
        return redirect('login')

    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully.')
        return redirect('dashboard')

    return redirect('dashboard')

from django.template.loader import get_template
from django.http import HttpResponse
from xhtml2pdf import pisa

@login_required
def download_report(request):
    tasks = Task.objects.filter(user=request.user)
    template_path = 'report_template.html'
    context = {'tasks': tasks}
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="task_report.pdf"'
    template = get_template(template_path)
    html = template.render(context)
    pisa.CreatePDF(html, dest=response)
    return response



from django.contrib.auth.models import User

@login_required
def task_management_view(request):
    tasks = Task.objects.filter(user=request.user)

    if request.method == 'POST':
        title = request.POST.get('task_title')
        description = request.POST.get('task_desc')
        Task.objects.create(user=request.user, title=title, description=description, status='pending')
        messages.success(request, "Task added successfully.")
        return redirect('task_management')

    return render(request, 'task_management.html', {'tasks': tasks})







@login_required
def edit_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)

    if request.method == 'POST':
        task.title = request.POST.get('task_title')
        task.description = request.POST.get('task_desc')
        task.status = request.POST.get('task_status')  # ✅ Add this line
        task.save()
        messages.success(request, "Task updated.")
        return redirect('dashboard')

    return render(request, 'edit_task.html', {'task': task})

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    messages.success(request, "Task deleted.")
    return redirect('task_management')
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from .models import Task

def assign_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    members = User.objects.all()

    if request.method == 'POST':
        selected_member_ids = request.POST.getlist('assigned_to')  # multiple member IDs
        selected_members = User.objects.filter(id__in=selected_member_ids)
        task.assigned_to.set(selected_members)  # ✅ use .set(), not =
        return redirect('task_management')

    return render(request, 'assign_task.html', {'task': task, 'members': members})



@login_required
def my_tasks(request):
    tasks = Task.objects.filter(assigned_to=request.user)
    return render(request, 'my_tasks.html', {'tasks': tasks})


@login_required
def create_task_multi(request):
    if request.method == 'POST':
        title = request.POST.get('task_title')
        description = request.POST.get('task_desc')
        member_ids = request.POST.getlist('assigned_to')

        task = Task.objects.create(
            user=request.user,
            title=title,
            description=description,
            status='pending'
        )
        task.assigned_to.set(member_ids)
        messages.success(request, "Task with members created successfully.")
        return redirect('task_management')

    members = User.objects.exclude(id=request.user.id)
    return render(request, 'create_task_with_members.html', {'members': members})

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task, Team
from django.contrib.auth.models import User
from django.contrib import messages

@login_required
def create_team(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        member_ids = request.POST.getlist('members')
        team = Team.objects.create(name=name)
        team.members.set(User.objects.filter(id__in=member_ids))
        team.save()
        messages.success(request, "Team created successfully.")
        return redirect('task_management')
    members = User.objects.all()
    return render(request, 'create_team.html', {'members': members})

@login_required
def assign_team_to_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    teams = Team.objects.all()
    if request.method == 'POST':
        team_id = request.POST.get('team')
        member_ids = request.POST.getlist('assigned_to')
        task.team = Team.objects.get(id=team_id)
        task.assigned_to.set(User.objects.filter(id__in=member_ids))
        task.save()
        messages.success(request, "Task assigned to team successfully.")
        return redirect('task_management')
    return render(request, 'assign_team_to_task.html', {
        'task': task,
        'teams': teams,
        'members': User.objects.all()
    })

def task_management(request):
    tasks = Task.objects.all()
    teams = Team.objects.all()
    return render(request, 'task_management.html', {'tasks': tasks, 'teams': teams})


@login_required
def user_profile(request):
    user = request.user
    tasks = Task.objects.filter(user=user)  # user field ধরে ধরে
    
    return render(request, 'user_profile.html', {
        'user': user,
        'tasks': tasks
    })
@login_required
def calendar_view(request):
    return render(request, 'calendar.html')

@login_required
def task_calendar_data(request):
    tasks = Task.objects.filter(user=request.user)
    events = []

    for task in tasks:
        events.append({
            "title": task.title,
            "start": task.created_at.strftime('%Y-%m-%d'),
            "url": f"/task/{task.id}/",  # চাইলে detail page বানাও
        })

    return JsonResponse(events, safe=False)

#callender

import json
from django.core.serializers.json import DjangoJSONEncoder
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Task
@login_required
def calendar_view(request):
    tasks = Task.objects.filter(user=request.user)
    task_events = []

    for task in tasks:
        if task.created_at:
            task_events.append({
                'title': task.title,
                'start': task.created_at.isoformat(),
                'description': task.description,
            })

    return render(request, 'calendar_view.html', {
        'tasks_json': json.dumps(task_events, cls=DjangoJSONEncoder)
    })

#  DEshbord chart

from django.db.models.functions import TruncMonth
from django.db.models import Count
import calendar

def dashboard_view(request):
    tasks_by_month = Task.objects.annotate(
        month=TruncMonth('created_at')
    ).values('month').annotate(
        count=Count('id')
    ).order_by('month')

    monthly_labels = []
    monthly_counts = []

    for item in tasks_by_month:
        month_num = item['month'].month if item['month'] else 0
        month_name = calendar.month_abbr[month_num]
        monthly_labels.append(month_name)
        monthly_counts.append(item['count'])

    context = {
        'monthly_labels': monthly_labels,
        'monthly_task_counts': monthly_counts,
        'pending_tasks': Task.objects.filter(status='pending').count(),
        'completed_tasks': Task.objects.filter(status='completed').count(),
        

    }

    return render(request, 'your_dashboard.html', context)

from django.utils import timezone
def dashboard_view(request):
    # Example data - replace with your actual query
    monthly_data = Task.objects.filter(created_at__month=timezone.now().month)
    
    context = {
        'monthly_labels': json.dumps(['Week 1', 'Week 2', 'Week 3', 'Week 4']),
        'monthly_task_counts': json.dumps([len(weekly_tasks) for weekly_tasks in monthly_data]),
        'pending_tasks': Task.objects.filter(status='pending').count(),
        'completed_tasks': Task.objects.filter(status='completed').count()
    }
    return render(request, 'dashboard.html', context)
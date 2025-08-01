from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import Task, Team

# ✅ Show teams where user is a member
class MembershipInline(admin.TabularInline):
    model = Team.members.through
    extra = 0
    verbose_name_plural = "Teams"

# ✅ Show tasks assigned to user
class AssignedTaskInline(admin.TabularInline):
    model = Task.assigned_to.through
    extra = 0
    verbose_name_plural = "Assigned Tasks"

# ✅ Custom UserAdmin
class CustomUserAdmin(BaseUserAdmin):
    inlines = [MembershipInline, AssignedTaskInline]

# ✅ Unregister old UserAdmin and register new one
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# ✅ Your Team admin
class TaskInline(admin.TabularInline):
    model = Task
    extra = 0

class MemberInline(admin.TabularInline):
    model = Team.members.through
    extra = 0

class TeamAdmin(admin.ModelAdmin):
    inlines = [TaskInline, MemberInline]

admin.site.register(Task)
admin.site.register(Team, TeamAdmin)

from django import forms
from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.forms import UserChangeForm as DjangoUserChangeForm
from .models import Task

# ---------------- Task Admin ----------------
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'text', 'created_at')
    list_filter = ('user', 'created_at')
    search_fields = ('text', 'user__username', 'user__email')
    ordering = ('-created_at',)
    list_per_page = 20

admin.site.register(Task, TaskAdmin)

# ---------------- Custom User Form ----------------
class CustomUserChangeForm(DjangoUserChangeForm):
    class Meta(DjangoUserChangeForm.Meta):
        model = User
        fields = '__all__'
        widgets = {
            'username': forms.TextInput(attrs={'autocomplete': 'off'}),
            'email': forms.EmailInput(attrs={'autocomplete': 'off'}),
        }

# ---------------- User Admin ----------------
class CustomUserAdmin(BaseUserAdmin):
    form = CustomUserChangeForm
    list_display = ('username', 'email', 'is_staff', 'is_active', 'task_count')

    def task_count(self, obj):
        # Use 'tasks' because of related_name in Task model
        return obj.tasks.count()
    task_count.short_description = 'Number of Tasks'

# Replace default User admin
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

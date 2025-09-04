from django.contrib import admin

# Register your models here.
# platform/admin.py
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, StudentProfile, InstructorProfile, Course, Lesson, StudentProgress

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    fieldsets = BaseUserAdmin.fieldsets + (("Role", {"fields": ("role",)}),)

admin.site.register(StudentProfile)
admin.site.register(InstructorProfile)
admin.site.register(Course)
admin.site.register(Lesson)
admin.site.register(StudentProgress)

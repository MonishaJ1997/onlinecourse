from django.db import models

# Create your models here.
# platform/models.py
from django.contrib.auth.models import AbstractUser
from django.conf import settings
from django.db import models

# ---------- Helpers ----------
def student_avatar_path(instance, filename):
    return f"students/user_{instance.user_id}/{filename}"

def instructor_avatar_path(instance, filename):
    return f"instructors/user_{instance.user_id}/{filename}"

def student_submission_path(instance, filename):
    return f"student_submissions/user_{instance.student.user_id}/{filename}"

# ---------- User ----------
class User(AbstractUser):
    ROLE_STUDENT = "student"
    ROLE_INSTRUCTOR = "instructor"
    ROLE_CHOICES = [
        (ROLE_STUDENT, "Student"),
        (ROLE_INSTRUCTOR, "Instructor"),
    ]
    role = models.CharField(max_length=16, choices=ROLE_CHOICES, default=ROLE_STUDENT)

    def is_student(self):
        return self.role == self.ROLE_STUDENT

    def is_instructor(self):
        return self.role == self.ROLE_INSTRUCTOR

# ---------- Profiles ----------
class StudentProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="student_profile")
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to=student_avatar_path, blank=True, null=True)

    def __str__(self):
        return f"StudentProfile({self.user.username})"

class InstructorProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="instructor_profile")
    bio = models.TextField(blank=True)
    avatar = models.ImageField(upload_to=instructor_avatar_path, blank=True, null=True)

    def __str__(self):
        return f"InstructorProfile({self.user.username})"

# ---------- Course System ----------
class Course(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    instructors = models.ManyToManyField(settings.AUTH_USER_MODEL, related_name="courses_teaching", blank=True)

    def __str__(self):
        return self.title

class Lesson(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="lessons")
    title = models.CharField(max_length=255)
    content = models.TextField(blank=True)

    def __str__(self):
        return f"{self.course.title} — {self.title}"

class StudentProgress(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name="progress")
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name="progress_entries")
    progress_percent = models.PositiveSmallIntegerField(default=0)
    submission_file = models.FileField(upload_to=student_submission_path, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.student.user.username} — {self.lesson.title} ({self.progress_percent}%)"

# platform/signals.py
from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from .models import StudentProfile, InstructorProfile

User = get_user_model()

@receiver(post_save, sender=User)
def create_profile(sender, instance, created, **kwargs):
    if not created:
        return
    if instance.role == User.ROLE_STUDENT:
        StudentProfile.objects.create(user=instance)
    elif instance.role == User.ROLE_INSTRUCTOR:
        InstructorProfile.objects.create(user=instance)

@receiver(pre_delete, sender=StudentProfile)
def cleanup_student_data(sender, instance, **kwargs):
    if instance.avatar:
        instance.avatar.delete(save=False)
    for progress in instance.progress.all():
        if progress.submission_file:
            progress.submission_file.delete(save=False)
    instance.progress.all().delete()

@receiver(pre_delete, sender=InstructorProfile)
def cleanup_instructor_data(sender, instance, **kwargs):
    if instance.avatar:
        instance.avatar.delete(save=False)

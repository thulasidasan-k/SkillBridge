
from django.db import models
from django.conf import settings


class StudentProfile(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='student_profile'
    )

    headline = models.CharField(max_length=200, blank=True)
    bio = models.TextField(blank=True)
    phone = models.CharField(max_length=15, blank=True)
    location = models.CharField(max_length=150, blank=True)

    university = models.CharField(max_length=200, blank=True)
    degree = models.CharField(max_length=150, blank=True)
    graduation_year = models.PositiveIntegerField(
        null=True,
        blank=True
    )

    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)

    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    profile_picture = models.FileField(
    upload_to='profiles/',
    blank=True,
    null=True
)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username} - Student"

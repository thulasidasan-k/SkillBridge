
from django.db import models
from django.conf import settings
from jobs.models import Job
from skills.models import Skill


class MatchResult(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='match_results'
    )

    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name='match_results'
    )

    matched_skills = models.ManyToManyField(
        Skill,
        related_name='matched_results',
        blank=True
    )

    missing_skills = models.ManyToManyField(
        Skill,
        related_name='missing_results',
        blank=True
    )

    match_percentage = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=0
    )

    calculated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('student', 'job')

    def __str__(self):
        return f"{self.student.username} - {self.job.title} - {self.match_percentage}%"

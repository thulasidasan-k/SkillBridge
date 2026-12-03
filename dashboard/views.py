
from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Count

from jobs.models import Job
from applications.models import JobApplication
from matching.models import MatchResult
from skills.models import StudentSkill


@login_required
def dashboard_home(request):

    user = request.user

    context = {}

    if user.role == 'student':

        context['total_skills'] = StudentSkill.objects.filter(
            student=user
        ).count()

        context['total_applications'] = JobApplication.objects.filter(
            student=user
        ).count()

        context['pending_applications'] = JobApplication.objects.filter(
            student=user,
            status='pending'
        ).count()

        context['recommended_jobs'] = MatchResult.objects.filter(
            student=user
        ).select_related('job').order_by('-match_percentage')[:5]

    elif user.role == 'recruiter':

        context['total_jobs'] = Job.objects.filter(
            recruiter=user
        ).count()

        context['active_jobs'] = Job.objects.filter(
            recruiter=user,
            status='active'
        ).count()

        context['total_applications'] = JobApplication.objects.filter(
            job__recruiter=user
        ).count()

        context['recent_applications'] = JobApplication.objects.filter(
            job__recruiter=user
        ).select_related('student', 'job').order_by('-applied_at')[:5]

    elif user.role == 'admin':

        context['total_students'] = user.__class__.objects.filter(
            role='student'
        ).count()

        context['total_recruiters'] = user.__class__.objects.filter(
            role='recruiter'
        ).count()

        context['total_jobs'] = Job.objects.count()

        context['total_applications'] = JobApplication.objects.count()

    return render(request, 'dashboard/home.html', context)

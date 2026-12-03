
from decimal import Decimal

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from jobs.models import Job
from skills.models import StudentSkill
from .models import MatchResult


@login_required
def recommended_jobs(request):

    if request.user.role != 'student':
        messages.error(request, 'Only students can view job recommendations.')
        return redirect('dashboard:home')

    student_skill_ids = set(
        StudentSkill.objects.filter(
            student=request.user
        ).values_list('skill_id', flat=True)
    )

    jobs = Job.objects.filter(
        status='active'
    ).prefetch_related('required_skills')

    recommendations = []

    for job in jobs:

        required_skills = list(job.required_skills.all())

        if not required_skills:
            continue

        matched_skills = [
            skill for skill in required_skills
            if skill.id in student_skill_ids
        ]

        missing_skills = [
            skill for skill in required_skills
            if skill.id not in student_skill_ids
        ]

        percentage = (
            len(matched_skills) / len(required_skills)
        ) * 100

        match_result, created = MatchResult.objects.update_or_create(
            student=request.user,
            job=job,
            defaults={
                'match_percentage': Decimal(str(round(percentage, 2)))
            }
        )

        match_result.matched_skills.set(matched_skills)
        match_result.missing_skills.set(missing_skills)

        recommendations.append(match_result)

    recommendations.sort(
        key=lambda item: item.match_percentage,
        reverse=True
    )

    return render(request, 'matching/recommended_jobs.html', {
        'recommendations': recommendations
    })

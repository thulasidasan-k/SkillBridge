
from django.db import models
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Job
from .forms import JobForm


@login_required
def create_job(request):

    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can post jobs.')
        return redirect('dashboard:home')

    if request.method == 'POST':
        form = JobForm(request.POST)

        if form.is_valid():
            job = form.save(commit=False)
            job.recruiter = request.user
            job.save()
            form.save_m2m()

            messages.success(
                request,
                'Job posted successfully!'
            )

            return redirect('jobs:my_jobs')

    else:
        form = JobForm()

    return render(request, 'jobs/create_job.html', {
        'form': form
    })


@login_required
def my_jobs(request):

    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can access this page.')
        return redirect('dashboard:home')

    jobs = Job.objects.filter(
        recruiter=request.user
    ).order_by('-created_at')

    return render(request, 'jobs/my_jobs.html', {
        'jobs': jobs
    })

@login_required
def edit_job(request, job_id):

    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can edit jobs.')
        return redirect('dashboard:home')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    if request.method == 'POST':
        form = JobForm(request.POST, instance=job)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Job updated successfully!'
            )

            return redirect('jobs:my_jobs')

    else:
        form = JobForm(instance=job)

    return render(request, 'jobs/edit_job.html', {
        'form': form,
        'job': job
    })


@login_required
def delete_job(request, job_id):

    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can delete jobs.')
        return redirect('dashboard:home')

    job = get_object_or_404(
        Job,
        id=job_id,
        recruiter=request.user
    )

    if request.method == 'POST':
        job.delete()

        messages.success(
            request,
            'Job deleted successfully!'
        )

    return redirect('jobs:my_jobs')

@login_required
def browse_jobs(request):

    if request.user.role != 'student':
        messages.error(request, 'Only students can browse jobs.')
        return redirect('dashboard:home')

    query = request.GET.get('q', '')

    jobs = Job.objects.filter(
        status='active'
    ).order_by('-created_at')

    if query:
        jobs = jobs.filter(
            models.Q(title__icontains=query) |
            models.Q(company_name__icontains=query) |
            models.Q(location__icontains=query)
        )

    return render(request, 'jobs/browse_jobs.html', {
        'jobs': jobs,
        'query': query
    })

@login_required
def job_detail(request, job_id):

    if request.user.role != 'student':
        messages.error(request, 'Only students can view job details.')
        return redirect('dashboard:home')

    job = get_object_or_404(
        Job,
        id=job_id,
        status='active'
    )

    from applications.models import JobApplication

    has_applied = JobApplication.objects.filter(
        student=request.user,
        job=job
    ).exists()

    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'has_applied': has_applied
    })




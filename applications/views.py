
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from jobs.models import Job
from .models import JobApplication
from .forms import JobApplicationForm, ApplicationStatusForm
from notifications.models import Notification

@login_required
def update_application_status(request, application_id):
    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can update application status.')
        return redirect('dashboard:home')

    application = get_object_or_404(
        JobApplication,
        id=application_id,
        job__recruiter=request.user
    )

    if request.method == 'POST':
        form = ApplicationStatusForm(request.POST, instance=application)

        if form.is_valid():
            form.save()
            Notification.objects.create(recipient=application.student,
                                        title='Application Status Updated',
                                        message=f'Your application for {application.job.title} has been updated to {application.status}.',
                                        notification_type='status')
            messages.success(request, 'Application status updated successfully!')
            return redirect('applications:recruiter_applications')
    else:
        form = ApplicationStatusForm(instance=application)

    return render(request, 'applications/update_status.html', {
        'form': form,
        'application': application
    })


@login_required
def apply_job(request, job_id):

    if request.user.role != 'student':
        messages.error(request, 'Only students can apply for jobs.')
        return redirect('dashboard:home')

    job = get_object_or_404(
        Job,
        id=job_id,
        status='active'
    )

    if JobApplication.objects.filter(
        student=request.user,
        job=job
    ).exists():
        messages.warning(
            request,
            'You have already applied for this job.'
        )
        return redirect('jobs:detail', job_id=job.id)

    if request.method == 'POST':
        form = JobApplicationForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            application = form.save(commit=False)
            application.student = request.user
            application.job = job
            application.save()
            Notification.objects.create(
                recipient=job.recruiter,
                title='New Job Application',
                message=f'{request.user.username} has applied for your job: {job.title}.',
                notification_type='application')

            messages.success(
                request,
                'Your job application submitted successfully!'
            )

            return redirect('jobs:detail', job_id=job.id)

    else:
        form = JobApplicationForm()

    return render(request, 'applications/apply_job.html', {
        'form': form,
        'job': job
    })
@login_required
def my_applications(request):
    if request.user.role != 'student':
        messages.error(request, 'Only students can view their applications.')
        return redirect('dashboard:home')

    applications = JobApplication.objects.filter(
        student=request.user
    ).select_related('job').order_by('-applied_at')

    return render(request, 'applications/my_applications.html', {
        'applications': applications
    })
@login_required
def recruiter_applications(request):
    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can view applications.')
        return redirect('dashboard:home')

    applications = JobApplication.objects.filter(
        job__recruiter=request.user
    ).select_related('job', 'student').order_by('-applied_at')

    return render(request, 'applications/recruiter_applications.html', {
        'applications': applications
    })

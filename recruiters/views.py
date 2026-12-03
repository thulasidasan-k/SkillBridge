
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import RecruiterProfile
from .forms import RecruiterProfileForm


@login_required
def recruiter_profile_view(request):

    if request.user.role != 'recruiter':
        messages.error(request, 'Only recruiters can access this profile.')
        return redirect('dashboard:home')

    profile, created = RecruiterProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = RecruiterProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Company profile updated successfully!'
            )
            return redirect('recruiters:profile')

    else:
        form = RecruiterProfileForm(instance=profile)

    return render(request, 'recruiters/profile.html', {
        'form': form,
        'profile': profile
    })

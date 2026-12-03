
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import StudentProfile
from .forms import StudentProfileForm


@login_required
def profile_view(request):

    if request.user.role != 'student':
        messages.error(request, 'Only students can access this profile.')
        return redirect('dashboard:home')

    profile, created = StudentProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = StudentProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your profile has been updated successfully!'
            )

            return redirect('students:profile')

    else:
        form = StudentProfileForm(instance=profile)

    return render(request, 'students/profile.html', {
        'form': form,
        'profile': profile
    })

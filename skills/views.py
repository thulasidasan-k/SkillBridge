
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import StudentSkill
from .forms import StudentSkillForm


@login_required
def skills_view(request):

    if request.user.role != 'student':
        messages.error(request, 'Only students can manage skills.')
        return redirect('dashboard:home')

    if request.method == 'POST':
        form = StudentSkillForm(request.POST)

        if form.is_valid():
            student_skill = form.save(commit=False)
            student_skill.student = request.user
            student_skill.save()

            messages.success(request, 'Skill added successfully!')
            return redirect('skills:list')

    else:
        form = StudentSkillForm()

    student_skills = StudentSkill.objects.filter(
        student=request.user
    ).select_related('skill')

    return render(request, 'skills/skills.html', {
        'form': form,
        'student_skills': student_skills
    })


@login_required
def delete_skill(request, skill_id):

    if request.user.role != 'student':
        return redirect('dashboard:home')

    if request.method == 'POST':
        skill = get_object_or_404(
            StudentSkill,
            id=skill_id,
            student=request.user
        )

        skill.delete()
        messages.success(request, 'Skill deleted successfully!')

    return redirect('skills:list')

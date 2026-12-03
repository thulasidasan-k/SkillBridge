
from decimal import Decimal

from skills.models import StudentSkill
from .models import MatchResult


def calculate_match(student, job):

    # Get student's skills
    student_skill_ids = set(
        StudentSkill.objects.filter(
            student=student
        ).values_list('skill_id', flat=True)
    )

    # Get job's required skills
    required_skill_ids = set(
        job.required_skills.values_list('id', flat=True)
    )

    # Find matched and missing skills
    matched_ids = student_skill_ids & required_skill_ids
    missing_ids = required_skill_ids - student_skill_ids

    # Calculate percentage
    total_skills = len(required_skill_ids)

    if total_skills > 0:
        percentage = (
            len(matched_ids) / total_skills
        ) * 100
    else:
        percentage = 0

    # Save matching result
    result, created = MatchResult.objects.get_or_create(
        student=student,
        job=job
    )

    result.match_percentage = Decimal(
        str(round(percentage, 2))
    )

    result.save()

    result.matched_skills.set(matched_ids)
    result.missing_skills.set(missing_ids)

    return result

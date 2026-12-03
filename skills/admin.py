
from django.contrib import admin
from .models import Skill, StudentSkill


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('name',)


@admin.register(StudentSkill)
class StudentSkillAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'student',
        'skill',
        'level',
        'years_of_experience'
    )
    list_filter = ('level',)
    search_fields = ('student__username', 'skill__name')

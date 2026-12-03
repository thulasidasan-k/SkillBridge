
from django.contrib import admin
from .models import Job


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'company_name',
        'job_type',
        'location',
        'status',
        'created_at',
    )

    list_filter = ('job_type', 'experience_level', 'status')
    search_fields = ('title', 'company_name', 'location')
    filter_horizontal = ('required_skills',)

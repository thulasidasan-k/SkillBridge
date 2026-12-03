
from django.contrib import admin
from .models import JobApplication


@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'student',
        'job',
        'status',
        'applied_at',
    )

    list_filter = ('status', 'applied_at')
    search_fields = (
        'student__username',
        'job__title',
    )

    readonly_fields = ('applied_at', 'updated_at')

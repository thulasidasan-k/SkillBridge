
from django.contrib import admin
from .models import MatchResult


@admin.register(MatchResult)
class MatchResultAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'student',
        'job',
        'match_percentage',
        'calculated_at',
    )

    search_fields = (
        'student__username',
        'job__title',
    )

    list_filter = ('calculated_at',)


from django.urls import path
from . import views

app_name = 'matching'

urlpatterns = [
    path(
        'recommended-jobs/',
        views.recommended_jobs,
        name='recommended_jobs'
    ),
]

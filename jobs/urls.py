
from django.urls import path
from . import views

app_name = 'jobs'

urlpatterns = [
    # Recruiter URLs
    path('create/', views.create_job, name='create'),
    path('my-jobs/', views.my_jobs, name='my_jobs'),
    path('edit/<int:job_id>/', views.edit_job, name='edit'),
    path('delete/<int:job_id>/', views.delete_job, name='delete'),

    # Student URLs
    path('browse/', views.browse_jobs, name='browse'),
    path('detail/<int:job_id>/', views.job_detail, name='detail'),
]

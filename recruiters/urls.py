
from django.urls import path
from . import views

app_name = 'recruiters'

urlpatterns = [
    path('profile/', views.recruiter_profile_view, name='profile'),
]

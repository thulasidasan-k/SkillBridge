
from django.urls import path
from . import views

app_name = 'skills'

urlpatterns = [
    path('', views.skills_view, name='list'),
    path('delete/<int:skill_id>/', views.delete_skill, name='delete'),
]

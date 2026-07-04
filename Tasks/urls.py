from django.urls import path
from . import views
from django.contrib.auth.mixins import LoginRequiredMixin

urlpatterns = [
    path('', views.TaskListView.as_view(), name='task_list'),
    path('tasks/', views.TaskListView.as_view(), name='task_list'),
    path('tasks/<int:pk>/', views.TaskDetailView.as_view(), name='task_detail'),
    path('tasks/create/', views.TaskCreateView.as_view(), name='task_create'),
    path('tasks/<int:pk>/update/', views.TaskUpdateView.as_view(), name='task_update'),
    
]
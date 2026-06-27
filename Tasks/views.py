from .models import Task, Comment
from django.shortcuts import render
from django.views.generic import ListView


class TaskListView(ListView):
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'



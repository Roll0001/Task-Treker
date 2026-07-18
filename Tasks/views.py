from .models import Task, Comment
from django.shortcuts import render, redirect
from django.views.generic import CreateView, DetailView, ListView, UpdateView
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from .forms import TaskForm
from django.contrib.auth.mixins import LoginRequiredMixin
from .mixins import UserIsOwnerOrExecuterMixin
from django.db.models import Q

class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'task_list.html'
    context_object_name = 'tasks'

    def get_queryset(self):
        return Task.objects.filter(Q(author=self.request.user) | Q(executors__id=self.request.user.id)).order_by('-created_at')
        if search_query:
            return Task.objects.filter(title__icontains=search_query, author=self.request.user).order_by('-created_at') 
        return Task.objects.filter(author=self.request.user).order_by('-created_at')


class TaskDetailView(LoginRequiredMixin, UserIsOwnerOrExecuterMixin, DetailView):
    model = Task
    template_name = 'task_detail.html'
    context_object_name = 'task'

    def post(self, request, *args, **kwargs):
            comment = request.POST.get('content')
            comment_object = Comment.objects.create(
                task=self.get_object(),
                author=request.user,
                content=comment
            )
            return redirect('task_detail', self.get_object().pk)

class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    template_name = 'task_form.html'
    form_class = TaskForm
    success_url = reverse_lazy('task_list')

    def form_valid(self, form):
        form.instance.author = self.request.user
        
        return super().form_valid(form)


class TaskUpdateView(LoginRequiredMixin, UserIsOwnerOrExecuterMixin, UpdateView):
    model = Task
    template_name = 'task_form.html'
    form_class = TaskForm
    success_url = reverse_lazy('task_list')


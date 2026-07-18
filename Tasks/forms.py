from django import forms
from .models import Task
from django.contrib.auth.models import User

class TaskForm(forms.ModelForm):
    deadline = forms.DateTimeField(widget=forms.DateTimeInput(attrs={'type': 'datetime-local'}), required=False)
    executors = forms.ModelMultipleChoiceField(queryset=User.objects.all(), required=False)
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] =  'form-control'

    class Meta:
        model = Task
        fields = ['title', 'description', 'status', 'priority', 'deadline', 'executors']
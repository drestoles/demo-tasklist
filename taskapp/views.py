from django.shortcuts import render, redirect
from django.views.generic import FormView
from django.views.generic.list import ListView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView

from .forms import TaskForm
from .models import *
# Create your views here.

class TaskListView(ListView):
    model = Task
    template_name = "taskapp/task_list.html"

    def post(self, request, *args, **kwargs):
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.profile = Profile.objects.get(user=request.user)
            task.save()
            return self.get(request, *args, **kwargs)
        else:
            self.object_list = self.get_queryset(**kwargs)
            context = self.get_context_data(**kwargs)
            context["form"] = form
            return self.render_to_response(context)
        
    def get(self, request, *args, **kwargs):
        self.object_list = self.get_queryset(**kwargs)
        context = self.get_context_data(**kwargs)
        context["form"] = TaskForm()
        return self.render_to_response(context)


class TaskDetailView(DetailView):
    model = Task
    template_name = "taskapp/task_detail.html"

    
class TaskCreateView(CreateView):
    model = Task
    form_class = TaskForm

    def form_valid(self, form):
        profile = Profile.objects.get(user=self.request.user)
        form.instance.profile = profile
        return super().form_valid(form)


class TaskUpdateView(UpdateView):
    model = Task
    form_class = TaskForm

    def form_valid(self, form):
        profile = Profile.objects.get(user=self.request.user)
        form.instance.profile = profile
        return super().form_valid(form)


class TaskAddView(FormView):
    """
    Form view for adding new tasks in the application.
    """
    template_name = "taskapp/task_add.html"
    form_class = TaskForm
    success_url = "/taskapp/list"

    def form_valid(self, form):
        tasks.append( (form.cleaned_data['task_name'], form.cleaned_data['task_date']) )
        return super().form_valid(form)



def task_list(request):
    """
    View for listing the tasks created by the application.
    """
    form = TaskForm()

    if request.method == 'POST':
        form = TaskForm(request.POST)

        if form.is_valid():
            task = form.save(commit=False)
            task.profile = Profile.objects.get(user=request.user)
            task.save()
            return redirect('task-detail', pk=task.pk)
        
    task_list = Task.objects.all()
    taskgroup_list = TaskGroup.objects.all()

    return render(request, "taskapp/task_list.html", {
        "task_list": task_list,
        "taskgroup_list": taskgroup_list,
        "form": form
    })

def task_detail(request, pk):
    task = Task.objects.get(id=pk)

    return render(request, "taskapp/task_detail.html", {
        "task": task,
    })


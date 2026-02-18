from django.shortcuts import render, redirect
from django.views.generic import FormView

from .forms import TaskForm
# Create your views here.

tasks = []
def task_list(request):
    """
    View for listing the tasks created by the application.
    """
    if request.method == "POST":
        form = TaskForm(request.POST)

        if form.is_valid():
            tasks.append( (form.cleaned_data['task_name'], form.cleaned_data['task_date']) )
            return redirect('/taskapp/list')

    else:
        form = TaskForm

    return render(request, "taskapp/task_list.html", {
        "tasks": tasks,
        "form": form
    })


class TaskListView(FormView):
    """
    Form view for adding new tasks in the application.
    """
    template_name = "taskapp/task_add.html"
    form_class = TaskForm
    success_url = "/taskapp/list"

    def form_valid(self, form):
        tasks.append( (form.cleaned_data['task_name'], form.cleaned_data['task_date']) )
        return super().form_valid(form)


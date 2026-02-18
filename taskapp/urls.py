from django.urls import path

from .views import task_list,TaskListView

urlpatterns = [
    path('list/', task_list, name="task-list"),
    path('add/', TaskListView.as_view(), name="add")
]

app_name = "taskapp"
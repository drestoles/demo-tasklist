from django.urls import path

from .views import *

urlpatterns = [
    path('list/', TaskListView.as_view(), name="task-list"),
    path('<int:pk>/', TaskDetailView.as_view(), name="task-detail"),
    path('<int:pk>/update', TaskUpdateView.as_view(), name="task-update"),
    path('add/', TaskCreateView.as_view(), name="task-add")
]

app_name="ledger"
from datetime import datetime

from django.db import models
from django.urls import reverse
# Create your models here.

class TaskGroup(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Task(models.Model):
    name = models.CharField(max_length=100)
    due_date = models.DateTimeField()
    taskgroup = models.ForeignKey(TaskGroup, on_delete=models.CASCADE, related_name='tasks')

    def __str__(self):
        return "{} due date on {}".format(self.name, self.due_date)
    
    def get_absolute_url(self):
        return reverse('task_detail', args=[int(self.pk)])
    
    @property
    def is_due(self):
        return datetime.now() >= self.due_date
    

    class Meta:
        ordering = ['due_date']
        unique_together = ['name', 'due_date']
        verbose_name = 'task'
        verbose_name_plural = 'tasks'
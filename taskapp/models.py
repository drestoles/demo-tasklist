from datetime import datetime

from django.contrib.auth.models import User
from django.db import models
from django.urls import reverse
# Create your models here.


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    year_level = models.IntegerField()
    course = models.CharField(max_length=10)
    
class TaskGroup(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Task(models.Model):
    name = models.CharField(max_length=100)
    due_date = models.DateTimeField()
    taskgroup = models.ForeignKey(TaskGroup, on_delete=models.CASCADE, related_name='tasks')
    profile = models.ForeignKey(Profile, on_delete=models.CASCADE, related_name='task_list', null=True, blank=True)
    task_image = models.ImageField(upload_to='images/', null=True)

    def __str__(self):
        return "{} due date on {}".format(self.name, self.due_date)
    
    def get_absolute_url(self):
        return reverse('ledger:task-detail', args=[str(self.pk)])
    
    @property
    def is_due(self):
        return datetime.now() >= self.due_date
    

    class Meta:
        ordering = ['due_date']
        unique_together = ['name', 'due_date']
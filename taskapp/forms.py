from django import forms

class TaskForm(forms.Form):
    """
    Form for handling Task objects.
    """
    task_name = forms.CharField(label="Task name")
    task_date = forms.DateField(label="Date")
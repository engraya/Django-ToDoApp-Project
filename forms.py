from django import forms

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

from django.forms import ModelForm

from .models import *


class TaskForm(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={'placeholder' : 'Add New tasks.....'}))
    
    class Meta:
        model = Task
        fields = '__all__'

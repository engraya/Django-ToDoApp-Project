from django.db import models

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# Create your models here.


class Task(models.Model):
    title = models.CharField(max_length=200)
    complete = models.BooleanField(default=False)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title




    
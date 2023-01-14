from django.contrib import admin

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# Register your models here.

from .models import *

admin.site.register(Task)




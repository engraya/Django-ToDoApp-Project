from django.apps import AppConfig

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper


class TasksConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'tasks'

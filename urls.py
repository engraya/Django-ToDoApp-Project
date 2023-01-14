from django.urls import path
from . import views

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper


urlpatterns = [
    path('', views.index, name="list"),
    path('update_tasks/<str:pk>/', views.updateTask, name="update_task"), 
    path('delete/<str:pk>/', views.deleteTask, name="delete"),
]
 
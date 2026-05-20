from django.urls import path
from .views import *
urlpatterns =[
    # path('',task_view)
    path('',TaskManager.as_view()),
    path('single_task/<int:pk>/',SingleTask.as_view())
]
from django.urls import path
from .api_views import (
    CategoryListCreateView,
    RestoreTaskView,
    TagListCreateView,
    TaskListCreateView,
    TaskRetrieveUpdateDestroyView,
    TrashTaskListView,
)

urlpatterns = [
    path("tasks/", TaskListCreateView.as_view(), name="api_tasks"),
    path("tasks/trash/", TrashTaskListView.as_view(), name="api_tasks_trash"),
    path("tasks/<int:pk>/", TaskRetrieveUpdateDestroyView.as_view(), name="api_task_detail"),
    path("tasks/<int:pk>/restore/", RestoreTaskView.as_view(), name="api_task_restore"),
    path("categories/", CategoryListCreateView.as_view(), name="api_categories"),
    path("tags/", TagListCreateView.as_view(), name="api_tags"),
]

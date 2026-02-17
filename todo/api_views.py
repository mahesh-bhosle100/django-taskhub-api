from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import get_object_or_404
from rest_framework import filters, generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.throttling import ScopedRateThrottle
from rest_framework.views import APIView

from .models import Category, Tag, Task
from .pagination import CustomTaskPagination
from .permissions import IsAuthenticatedReadOnlyOrManagerAdmin, IsOwnerOrAdmin
from .serializers import CategorySerializer, TagSerializer, TaskSerializer


def can_view_all_tasks(user):
    return bool(getattr(user, "is_admin_role", False) or getattr(user, "is_manager_role", False) or user.is_staff)


def base_task_queryset():
    return (
        Task.all_objects.select_related("user", "category", "last_modified_by")
        .prefetch_related("tags")
        .order_by("-created_at", "-id")
    )


class TaskListCreateView(generics.ListCreateAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    throttle_scope = "tasks"
    pagination_class = CustomTaskPagination
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ["completed", "priority", "category__name", "tags__name", "due_date"]
    search_fields = ["title", "description", "category__name", "tags__name"]
    ordering_fields = ["created_at", "updated_at", "due_date", "priority"]

    def get_queryset(self):
        queryset = base_task_queryset().filter(is_deleted=False)
        if can_view_all_tasks(self.request.user):
            return queryset.distinct()
        return queryset.filter(user=self.request.user).distinct()

    def perform_create(self, serializer):
        serializer.save(user=self.request.user, last_modified_by=self.request.user)


class TaskRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrAdmin]
    throttle_scope = "tasks_detail"

    def get_queryset(self):
        queryset = base_task_queryset().filter(is_deleted=False)
        if can_view_all_tasks(self.request.user):
            return queryset.distinct()
        return queryset.filter(user=self.request.user).distinct()

    def perform_update(self, serializer):
        serializer.save(last_modified_by=self.request.user)

    def perform_destroy(self, instance):
        instance.last_modified_by = self.request.user
        instance.save(update_fields=["last_modified_by", "updated_at"])
        instance.delete()


class TrashTaskListView(generics.ListAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    throttle_scope = "tasks_trash"
    pagination_class = CustomTaskPagination
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ["priority", "category__name"]
    ordering_fields = ["deleted_at", "updated_at"]

    def get_queryset(self):
        queryset = base_task_queryset().filter(is_deleted=True)
        if can_view_all_tasks(self.request.user):
            return queryset.distinct()
        return queryset.filter(user=self.request.user).distinct()


class RestoreTaskView(APIView):
    permission_classes = [IsAuthenticated]
    throttle_classes = [ScopedRateThrottle]
    throttle_scope = "tasks_restore"

    def post(self, request, pk):
        queryset = base_task_queryset().filter(is_deleted=True)
        if not can_view_all_tasks(request.user):
            queryset = queryset.filter(user=request.user)
        task = get_object_or_404(queryset, pk=pk)
        task.restore()
        task.last_modified_by = request.user
        task.save(update_fields=["last_modified_by", "updated_at"])
        serializer = TaskSerializer(task)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CategoryListCreateView(generics.ListCreateAPIView):
    queryset = Category.objects.all().order_by("name")
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticatedReadOnlyOrManagerAdmin]
    throttle_scope = "taxonomy"


class TagListCreateView(generics.ListCreateAPIView):
    queryset = Tag.objects.all().order_by("name")
    serializer_class = TagSerializer
    permission_classes = [IsAuthenticatedReadOnlyOrManagerAdmin]
    throttle_scope = "taxonomy"

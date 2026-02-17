# from rest_framework import generics
# from rest_framework.permissions import IsAuthenticated
# from .models import Task
# from .serializers import TaskSerializer
# from .permissions import IsOwnerOrAdmin

# class TaskRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = Task.objects.all()
#     serializer_class = TaskSerializer
#     permission_classes = [IsAuthenticated, IsOwnerOrAdmin]


from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task

@login_required
def task_list(request):
    tasks = Task.objects.select_related("category").prefetch_related("tags").filter(user=request.user, is_deleted=False)
    return render(request, 'todo/task_list.html', {'tasks': tasks})

@login_required
def task_create(request):
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST.get('description', '')
        Task.objects.create(user=request.user, title=title, description=description, last_modified_by=request.user)
        return redirect('task_list')
    return render(request, 'todo/task_create.html')


@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user, is_deleted=False)
    if request.method == 'POST':
        task.title = request.POST.get('title', task.title)
        task.description = request.POST.get('description', task.description)
        task.completed = 'completed' in request.POST
        task.last_modified_by = request.user
        task.save()
        return redirect('task_list')
    return render(request, 'todo/task_update.html', {'task': task})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user, is_deleted=False)
    if request.method == 'POST':
        task.last_modified_by = request.user
        task.save(update_fields=["last_modified_by", "updated_at"])
        task.delete()
        return redirect('task_list')
    return render(request, 'todo/task_delete.html', {'task': task})

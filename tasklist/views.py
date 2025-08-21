from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import Task

def index(request):
    taskos = Task.objects.all()
    return render(request, 'taskapp/index.html', {'task_list': taskos, 'title': 'Главная страница'})


@require_http_methods(['POST'])
@csrf_exempt
def add(request):
    title = request.POST['title']
    task = Task(title=title)
    task.save()
    return redirect('index')


def update(request, task_id):
    task = Task.objects.get(id=task_id)
    task.is_complete = not task.is_complete
    task.save()
    return redirect('index')


def delete(request, task_id):
    task = Task.objects.get(id=task_id)
    task.delete()
    return redirect()
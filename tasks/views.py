from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from .models import Task, KnowledgeTest

def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    return render(request, 'tasks/task_detail.html', {'task': task})

def knowledge_test(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    
    if request.method == 'POST':
        user_answer = request.POST.get('answer', '')
        test, created = KnowledgeTest.objects.get_or_create(
            task=task,
            defaults={
                'correct_answer': task.description[:100]  # First 100 chars as answer
            }
        )
        
        test.user_answer = user_answer
        test.is_correct = (user_answer.lower() in task.description.lower())
        test.save()
        
        return JsonResponse({
            'correct': test.is_correct,
            'correct_answer': test.correct_answer
        })
    
    test, created = KnowledgeTest.objects.get_or_create(task=task)
    return render(request, 'tasks/knowledge_test.html', {
        'task': task,
        'knowledge_test': test
    })
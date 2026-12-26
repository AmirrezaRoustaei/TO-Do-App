import json
from json import JSONDecodeError
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_http_methods
from .models import Task
from .validators import validate_task_data

def serialize(t):
    return {"id":t.id,"title":t.title,"description":t.description,"completed":t.completed,"priority":t.priority,
            "created_at":t.created_at.isoformat(),"updated_at":t.updated_at.isoformat()}
def payload(request):
    try: return json.loads(request.body.decode("utf-8"))
    except (JSONDecodeError,UnicodeDecodeError): raise ValueError("JSON نامعتبر است.")
@ensure_csrf_cookie
def home(request): return render(request,"tasks/index.html")
@require_http_methods(["GET","POST"])
def task_list_create(request):
    if request.method=="GET":
        return JsonResponse({"success":True,"data":[serialize(t) for t in Task.objects.all()]})
    try: values=validate_task_data(payload(request))
    except ValueError as e: return JsonResponse({"success":False,"error":str(e)},status=400)
    task=Task.objects.create(**values)
    return JsonResponse({"success":True,"data":serialize(task)},status=201)
@require_http_methods(["GET","PUT","PATCH","DELETE"])
def task_detail(request,task_id):
    try: task=Task.objects.get(pk=task_id)
    except Task.DoesNotExist: return JsonResponse({"success":False,"error":"وظیفه پیدا نشد."},status=404)
    if request.method=="GET": return JsonResponse({"success":True,"data":serialize(task)})
    if request.method=="DELETE":
        task.delete()
        return JsonResponse({"success":True,"message":"وظیفه حذف شد."})
    try: values=validate_task_data(payload(request),partial=request.method=="PATCH")
    except ValueError as e: return JsonResponse({"success":False,"error":str(e)},status=400)
    for key,value in values.items(): setattr(task,key,value)
    task.save()
    return JsonResponse({"success":True,"data":serialize(task)})

from django.urls import path
from tasks import views
urlpatterns=[path("",views.home),path("api/tasks/",views.task_list_create),path("api/tasks/<int:task_id>/",views.task_detail)]

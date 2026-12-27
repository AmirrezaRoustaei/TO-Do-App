import json
from django.test import TestCase
from django.urls import reverse
from .models import Task

class TaskAPITests(TestCase):
    def setUp(self):
        self.url="/api/tasks/"
        self.task=Task.objects.create(title="مطالعه",description="درس")
        self.detail=f"{self.url}{self.task.id}/"
    def send(self,method,url,data=None):
        return getattr(self.client,method)(url,data=json.dumps(data) if data is not None else None,
            content_type="application/json") if method in ("post","put","patch") else getattr(self.client,method)(url)
    def test_list(self): self.assertEqual(self.client.get(self.url).status_code,200)
    def test_create_valid(self): self.assertEqual(self.send("post",self.url,{"title":"تمرین"}).status_code,201)
    def test_create_blank_rejected(self): self.assertEqual(self.send("post",self.url,{"title":" "}).status_code,400)
    def test_100_char_boundary_accepted(self): self.assertEqual(self.send("post",self.url,{"title":"ا"*100}).status_code,201)
 
    def test_one_char_rejected(self): self.assertEqual(self.send("post",self.url,{"title":"ا"}).status_code,400)
    def test_two_char_boundary_accepted(self): self.assertEqual(self.send("post",self.url,{"title":"دو"}).status_code,201)
 
    def test_101_char_rejected(self): self.assertEqual(self.send("post",self.url,{"title":"الف"*101}).status_code,400)
    def test_detail(self): self.assertEqual(self.client.get(self.detail).status_code,200)
    def test_update(self): self.assertEqual(self.send("put",self.detail,{"title":"عنوان جدید","description":"شرح"}).status_code,200)
    def test_blank_update_rejected(self): self.assertEqual(self.send("patch",self.detail,{"title":""}).status_code,400)
    def test_toggle_status(self): self.assertEqual(self.send("patch",self.detail,{"completed":True}).status_code,200)
    def test_invalid_status_rejected(self): self.assertEqual(self.send("patch",self.detail,{"completed":"yes"}).status_code,400)
    def test_delete(self):
        self.assertEqual(self.client.delete(self.detail).status_code,200)
        self.assertFalse(Task.objects.filter(pk=self.task.pk).exists())
    def test_missing_id_404(self): self.assertEqual(self.client.get("/api/tasks/99999/").status_code,404)
    def test_persistence(self):
        r=self.send("post",self.url,{"title":"ماندگار"})
        self.assertTrue(Task.objects.filter(pk=r.json()["data"]["id"]).exists())
    def test_create_without_priority_defaults_to_medium(self):
        response = self.send("post", self.url, {"title": "وظیفه بدون اولویت"})
        self.assertEqual(response.status_code, 201)
        task = Task.objects.get(pk=response.json()["data"]["id"])
        self.assertEqual(task.priority, "Medium")

    def test_change_priority_to_high_and_list_reflects_it(self):
        response = self.send("patch", self.detail, {"priority": "High"})
        self.assertEqual(response.status_code, 200)
        self.task.refresh_from_db()
        self.assertEqual(self.task.priority, "High")
        listed = self.client.get(self.url).json()["data"]
        listed_task = next(item for item in listed if item["id"] == self.task.id)
        self.assertEqual(listed_task["priority"], "High")

    def test_invalid_priority_rejected(self):
        response = self.send("patch", self.detail, {"priority": "Urgent"})
        self.assertEqual(response.status_code, 400)


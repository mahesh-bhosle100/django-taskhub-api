from django.contrib.auth import get_user_model
from django.test import SimpleTestCase
from django.urls import reverse
from rest_framework.test import APITestCase

from .models import Category, Tag, Task


User = get_user_model()


class TodoUrlTests(SimpleTestCase):
    def test_task_create_url_resolves(self):
        self.assertEqual(reverse("task_create"), "/todo/create/")

    def test_task_update_url_resolves(self):
        self.assertEqual(reverse("task_update", args=[1]), "/todo/update/1/")

    def test_task_delete_url_resolves(self):
        self.assertEqual(reverse("task_delete", args=[1]), "/todo/delete/1/")


class TodoAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="user1", email="user1@example.com", password="StrongPass@123")
        self.user2 = User.objects.create_user(username="user2", email="user2@example.com", password="StrongPass@123")
        self.manager = User.objects.create_user(
            username="manager1",
            email="manager@example.com",
            password="StrongPass@123",
            role=User.ROLE_MANAGER,
        )
        self.category = Category.objects.create(name="Work")
        self.tag = Tag.objects.create(name="urgent")

    def auth(self, user):
        self.client.force_authenticate(user=user)

    def test_user_sees_only_own_tasks(self):
        Task.all_objects.create(user=self.user, title="u1-task", category=self.category)
        Task.all_objects.create(user=self.user2, title="u2-task", category=self.category)
        self.auth(self.user)
        response = self.client.get(reverse("api_tasks"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 1)

    def test_manager_can_see_all_tasks(self):
        Task.all_objects.create(user=self.user, title="u1-task", category=self.category)
        Task.all_objects.create(user=self.user2, title="u2-task", category=self.category)
        self.auth(self.manager)
        response = self.client.get(reverse("api_tasks"))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data["count"], 2)

    def test_task_create_and_soft_delete_restore(self):
        self.auth(self.user)
        create_payload = {
            "title": "build api",
            "description": "ship endpoints",
            "priority": "high",
            "category": self.category.name,
            "tags": [self.tag.name],
        }
        create_response = self.client.post(reverse("api_tasks"), create_payload, format="json")
        self.assertEqual(create_response.status_code, 201)
        task_id = create_response.data["id"]

        delete_response = self.client.delete(reverse("api_task_detail", args=[task_id]))
        self.assertEqual(delete_response.status_code, 204)
        self.assertTrue(Task.all_objects.get(pk=task_id).is_deleted)

        trash_response = self.client.get(reverse("api_tasks_trash"))
        self.assertEqual(trash_response.status_code, 200)
        self.assertEqual(trash_response.data["count"], 1)

        restore_response = self.client.post(reverse("api_task_restore", args=[task_id]), {}, format="json")
        self.assertEqual(restore_response.status_code, 200)
        self.assertFalse(Task.all_objects.get(pk=task_id).is_deleted)

    def test_category_tag_create_requires_manager_or_admin(self):
        self.auth(self.user)
        response = self.client.post(reverse("api_categories"), {"name": "Personal"}, format="json")
        self.assertEqual(response.status_code, 403)

        self.auth(self.manager)
        response = self.client.post(reverse("api_categories"), {"name": "Personal"}, format="json")
        self.assertEqual(response.status_code, 201)

    def test_filtering_and_pagination(self):
        self.auth(self.user)
        for i in range(7):
            task = Task.all_objects.create(
                user=self.user,
                title=f"task-{i}",
                priority="high" if i % 2 == 0 else "low",
                category=self.category,
            )
            task.tags.add(self.tag)

        response = self.client.get(reverse("api_tasks"), {"page": 1, "page_size": 5, "priority": "high"})
        self.assertEqual(response.status_code, 200)
        self.assertLessEqual(len(response.data["results"]), 5)
        for item in response.data["results"]:
            self.assertEqual(item["priority"], "high")


class TodoThrottleTests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="th-user", email="th@example.com", password="StrongPass@123")
        self.client.force_authenticate(user=self.user)

    def test_user_throttling_applies(self):
        url = reverse("api_tasks")
        response = None
        for _ in range(11):
            response = self.client.get(url)
        self.assertEqual(response.status_code, 429)

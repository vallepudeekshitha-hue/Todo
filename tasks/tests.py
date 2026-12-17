from django.test import TestCase
from django.urls import reverse

from .models import Task


class TaskBoardTests(TestCase):
    def test_task_board_displays_saved_tasks(self):
        task = Task.objects.create(title="Read a book")

        response = self.client.get(reverse("tasks:list"))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, task.title)
        self.assertTemplateUsed(response, "tasks/task_list.html")

    def test_create_task(self):
        response = self.client.post(
            reverse("tasks:list"),
            {
                "title": "Plan the week",
                "description": "Review my calendar",
                "due_date": "2026-12-20",
            },
        )

        self.assertRedirects(response, reverse("tasks:list"))
        self.assertTrue(Task.objects.filter(title="Plan the week").exists())

    def test_edit_and_toggle_task(self):
        task = Task.objects.create(title="Old title")

        response = self.client.post(
            reverse("tasks:edit", args=[task.pk]),
            {"title": "Updated title", "description": "", "due_date": ""},
        )
        task.refresh_from_db()
        self.assertRedirects(response, reverse("tasks:list"))
        self.assertEqual(task.title, "Updated title")

        response = self.client.post(reverse("tasks:toggle", args=[task.pk]))
        task.refresh_from_db()
        self.assertRedirects(response, reverse("tasks:list"))
        self.assertTrue(task.completed)

    def test_delete_task(self):
        task = Task.objects.create(title="Remove this task")

        response = self.client.post(reverse("tasks:delete", args=[task.pk]))

        self.assertRedirects(response, reverse("tasks:list"))
        self.assertFalse(Task.objects.filter(pk=task.pk).exists())

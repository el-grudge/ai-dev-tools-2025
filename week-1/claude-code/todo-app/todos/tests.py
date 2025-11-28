from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Todo

class TodoModelTest(TestCase):
    def test_create_todo_with_all_fields(self):
        due_date = timezone.now() + timezone.timedelta(days=7)
        todo = Todo.objects.create(
            title='Test TODO',
            description='Test description',
            due_date=due_date,
            resolved=False
        )
        self.assertEqual(todo.title, 'Test TODO')
        self.assertEqual(todo.description, 'Test description')
        self.assertEqual(todo.due_date, due_date)
        self.assertFalse(todo.resolved)

    def test_create_todo_minimal_fields(self):
        todo = Todo.objects.create(title='Minimal TODO')
        self.assertEqual(todo.title, 'Minimal TODO')
        self.assertEqual(todo.description, '')
        self.assertIsNone(todo.due_date)
        self.assertFalse(todo.resolved)

    def test_todo_string_representation(self):
        todo = Todo.objects.create(title='Test TODO')
        self.assertEqual(str(todo), 'Test TODO')

    def test_todo_default_resolved_is_false(self):
        todo = Todo.objects.create(title='Test TODO')
        self.assertFalse(todo.resolved)

    def test_todo_ordering(self):
        import time
        todo1 = Todo.objects.create(title='First')
        time.sleep(0.01)
        todo2 = Todo.objects.create(title='Second')
        todos = list(Todo.objects.all())
        self.assertEqual(todos[0], todo2)
        self.assertEqual(todos[1], todo1)

class TodoViewTest(TestCase):
    def setUp(self):
        self.todo = Todo.objects.create(
            title='Test TODO',
            description='Test description',
            resolved=False
        )

    def test_todo_list_view(self):
        response = self.client.get(reverse('todo_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test TODO')
        self.assertTemplateUsed(response, 'todos/todo_list.html')

    def test_todo_create_view_get(self):
        response = self.client.get(reverse('todo_create'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todos/todo_form.html')

    def test_todo_create_view_post(self):
        data = {
            'title': 'New TODO',
            'description': 'New description',
            'resolved': False
        }
        response = self.client.post(reverse('todo_create'), data)
        self.assertEqual(response.status_code, 302)
        self.assertTrue(Todo.objects.filter(title='New TODO').exists())

    def test_todo_update_view_get(self):
        response = self.client.get(reverse('todo_update', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todos/todo_form.html')
        self.assertContains(response, 'Test TODO')

    def test_todo_update_view_post(self):
        data = {
            'title': 'Updated TODO',
            'description': 'Updated description',
            'resolved': True
        }
        response = self.client.post(reverse('todo_update', args=[self.todo.pk]), data)
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertEqual(self.todo.title, 'Updated TODO')
        self.assertEqual(self.todo.description, 'Updated description')
        self.assertTrue(self.todo.resolved)

    def test_todo_delete_view_get(self):
        response = self.client.get(reverse('todo_delete', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'todos/todo_confirm_delete.html')

    def test_todo_delete_view_post(self):
        response = self.client.post(reverse('todo_delete', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Todo.objects.filter(pk=self.todo.pk).exists())

    def test_toggle_resolved(self):
        self.assertFalse(self.todo.resolved)
        response = self.client.get(reverse('toggle_resolved', args=[self.todo.pk]))
        self.assertEqual(response.status_code, 302)
        self.todo.refresh_from_db()
        self.assertTrue(self.todo.resolved)

        response = self.client.get(reverse('toggle_resolved', args=[self.todo.pk]))
        self.todo.refresh_from_db()
        self.assertFalse(self.todo.resolved)

    def test_home_page(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'home.html')

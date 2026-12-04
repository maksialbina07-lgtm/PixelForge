from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Article, ContactMessage, DesignTemplate


class PageTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.template = DesignTemplate.objects.create(
            slug='test-template',
            title='Test Template',
            subtitle='Test subtitle',
            description='Test description',
            category='landing',
            accent='#18a0fb',
            accent_secondary='#7c5cff',
            tags='Тест, Лендинг',
            is_featured=True,
        )
        cls.article = Article.objects.create(
            slug='test-article',
            title='Test Article',
            excerpt='Test excerpt',
            body='First paragraph.\n\nSecond paragraph.',
            category='design',
            published_at='2026-01-01',
        )

    def test_public_pages_return_200(self):
        urls = [
            'main:home',
            'main:features',
            'main:templates',
            'main:pricing',
            'main:about',
            'main:contact',
            'main:editor',
            'main:login',
            'main:register',
            'main:blog',
            'main:legal',
        ]
        for name in urls:
            with self.subTest(name=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)

    def test_editor_exposes_advanced_canvas_controls(self):
        response = self.client.get(reverse('main:editor'))
        for marker in ('id="undo-btn"', 'id="redo-btn"', 'id="zoom-value"', 'id="image-input"', 'id="remove-bg-btn"'):
            with self.subTest(marker=marker):
                self.assertContains(response, marker)

    def test_template_detail(self):
        response = self.client.get(self.template.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Template')

    def test_article_detail(self):
        response = self.client.get(self.article.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Article')

    def test_catalog_search(self):
        response = self.client.get(reverse('main:templates'), {'q': 'Test'})
        self.assertContains(response, 'Test Template')

    def test_contact_form_saves_message(self):
        response = self.client.post(
            reverse('main:contact'),
            {
                'name': 'Иван',
                'email': 'ivan@example.com',
                'topic': 'Продукт',
                'message': 'Здравствуйте!',
            },
        )
        self.assertRedirects(response, reverse('main:contact'))
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_dashboard_requires_login(self):
        response = self.client.get(reverse('main:dashboard'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('main:login'), response.url)

    def test_registration_and_project_creation(self):
        response = self.client.post(
            reverse('main:register'),
            {
                'username': 'designer',
                'email': 'designer@example.com',
                'password1': 'strong-password-123',
                'password2': 'strong-password-123',
            },
        )
        self.assertRedirects(response, reverse('main:dashboard'))
        self.assertTrue(User.objects.filter(username='designer').exists())

        response = self.client.post(reverse('main:dashboard'), {'name': 'Новый проект'})
        self.assertRedirects(response, reverse('main:dashboard'))
        self.assertEqual(self.client.get(reverse('main:dashboard')).status_code, 200)
        self.assertTrue(User.objects.get(username='designer').projects.filter(name='Новый проект').exists())

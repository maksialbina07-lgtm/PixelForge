from django.conf import settings
from django.db import models
from django.urls import reverse


class DesignTemplate(models.Model):
    """A ready-made design template shown in the catalog."""

    CATEGORY_CHOICES = [
        ('landing', 'Лендинги'),
        ('dashboard', 'Дашборды'),
        ('game', 'Игры'),
        ('mobile', 'Мобильные'),
        ('ecommerce', 'E-commerce'),
        ('portfolio', 'Портфолио'),
    ]

    slug = models.SlugField('слаг', max_length=80, unique=True)
    title = models.CharField('название', max_length=120)
    subtitle = models.CharField('подзаголовок', max_length=180)
    description = models.TextField('описание')
    category = models.CharField('категория', max_length=20, choices=CATEGORY_CHOICES)
    accent = models.CharField('основной цвет', max_length=9, default='#18a0fb')
    accent_secondary = models.CharField('второй цвет', max_length=9, default='#7c5cff')
    tags = models.CharField('теги', max_length=200, blank=True, help_text='Через запятую')
    is_featured = models.BooleanField('на главной', default=False)
    order = models.PositiveSmallIntegerField('порядок', default=0)
    created_at = models.DateTimeField('создан', auto_now_add=True)

    class Meta:
        ordering = ['order', 'title']
        verbose_name = 'шаблон'
        verbose_name_plural = 'шаблоны'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('main:template_detail', args=[self.slug])

    @property
    def tag_list(self):
        return [tag.strip() for tag in self.tags.split(',') if tag.strip()]

    @property
    def category_label(self):
        return dict(self.CATEGORY_CHOICES).get(self.category, self.category)


class Article(models.Model):
    """A blog post about design, product and engineering."""

    CATEGORY_CHOICES = [
        ('design', 'Дизайн'),
        ('engineering', 'Инженерия'),
        ('process', 'Процесс'),
        ('news', 'Новости'),
    ]

    slug = models.SlugField('слаг', max_length=90, unique=True)
    title = models.CharField('заголовок', max_length=160)
    excerpt = models.TextField('краткое описание', max_length=400)
    body = models.TextField('текст', help_text='Абзацы разделяйте пустой строкой')
    category = models.CharField('категория', max_length=20, choices=CATEGORY_CHOICES, default='design')
    author = models.CharField('автор', max_length=120, default='Команда PixelForge')
    read_time = models.PositiveSmallIntegerField('время чтения, мин', default=5)
    accent = models.CharField('акцент', max_length=9, default='#18a0fb')
    accent_secondary = models.CharField('второй акцент', max_length=9, default='#7c5cff')
    published_at = models.DateField('дата публикации')
    is_published = models.BooleanField('опубликовано', default=True)
    order = models.PositiveSmallIntegerField('порядок', default=0)

    class Meta:
        ordering = ['order', '-published_at']
        verbose_name = 'статья'
        verbose_name_plural = 'статьи'

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('main:article_detail', args=[self.slug])

    @property
    def category_label(self):
        return dict(self.CATEGORY_CHOICES).get(self.category, self.category)


class Project(models.Model):
    """A user project created from the dashboard."""

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='projects',
        verbose_name='владелец',
    )
    name = models.CharField('название', max_length=120)
    created_at = models.DateTimeField('создан', auto_now_add=True)
    updated_at = models.DateTimeField('обновлён', auto_now=True)

    class Meta:
        ordering = ['-updated_at']
        verbose_name = 'проект'
        verbose_name_plural = 'проекты'

    def __str__(self):
        return self.name

    @property
    def initials(self):
        parts = self.name.split()
        return ''.join(part[0] for part in parts[:2]).upper() or 'PF'


class ContactMessage(models.Model):
    """Message submitted through the contact form."""

    name = models.CharField('имя', max_length=120)
    email = models.EmailField('email')
    topic = models.CharField('тема', max_length=120, blank=True)
    message = models.TextField('сообщение')
    is_processed = models.BooleanField('обработано', default=False)
    created_at = models.DateTimeField('получено', auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'сообщение'
        verbose_name_plural = 'сообщения'

    def __str__(self):
        return f'{self.name} <{self.email}>'

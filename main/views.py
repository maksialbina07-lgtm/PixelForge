from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.views.decorators.http import require_POST

from .forms import ContactForm, ProjectForm, RegisterForm
from .models import Article, DesignTemplate, Project


def home(request):
    featured = DesignTemplate.objects.filter(is_featured=True)[:3]
    context = {
        'featured_templates': featured,
        'template_count': DesignTemplate.objects.count(),
    }
    return render(request, 'main/home.html', context)


def features(request):
    return render(request, 'main/features.html')


def templates(request):
    category = request.GET.get('category', '')
    query = request.GET.get('q', '').strip()
    items = DesignTemplate.objects.all()

    if category:
        items = items.filter(category=category)
    if query:
        items = items.filter(
            Q(title__icontains=query)
            | Q(subtitle__icontains=query)
            | Q(tags__icontains=query)
        )

    context = {
        'templates': items,
        'categories': DesignTemplate.CATEGORY_CHOICES,
        'active_category': category,
        'query': query,
    }
    return render(request, 'main/templates.html', context)


def template_detail(request, slug):
    item = get_object_or_404(DesignTemplate, slug=slug)
    related = DesignTemplate.objects.filter(category=item.category).exclude(pk=item.pk)[:3]
    if not related:
        related = DesignTemplate.objects.exclude(pk=item.pk)[:3]
    return render(request, 'main/template_detail.html', {'template': item, 'related': related})


def pricing(request):
    return render(request, 'main/pricing.html')


def blog(request):
    articles = Article.objects.filter(is_published=True)
    return render(request, 'main/blog.html', {'articles': articles})


def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug, is_published=True)
    related = Article.objects.filter(is_published=True).exclude(pk=article.pk)[:2]
    return render(request, 'main/article_detail.html', {'article': article, 'related': related})


def legal(request):
    return render(request, 'main/legal.html')


def about(request):
    team = [
        {
            'name': 'Алиса Морозова',
            'role': 'Со-основатель, CEO',
            'bio': '10 лет в продуктовом дизайне. Работала над интерфейсами для финтеха и игр.',
            'initials': 'АМ',
            'color': '#7c5cff',
        },
        {
            'name': 'Марк Волков',
            'role': 'Со-основатель, CTO',
            'bio': 'Строит движки рендеринга и всё, что летает быстрее 60 fps.',
            'initials': 'МВ',
            'color': '#18a0fb',
        },
        {
            'name': 'Нина Соколова',
            'role': 'Head of Design',
            'bio': 'Отвечает за язык интерфейса, дизайн-систему и качество каждого пикселя.',
            'initials': 'НС',
            'color': '#2bb673',
        },
        {
            'name': 'Илья Дёмин',
            'role': 'Lead Frontend',
            'bio': 'Превращает макеты в живой код и следит за тем, чтобы всё было плавно.',
            'initials': 'ИД',
            'color': '#ff8a3d',
        },
    ]
    timeline = [
        {'year': '2022', 'title': 'Первая строка кода', 'text': 'Два дизайнера и один инженер собрали прототип редактора в гараже.'},
        {'year': '2023', 'title': 'Публичная бета', 'text': '10 000 команд получили доступ к совместному редактированию.'},
        {'year': '2024', 'title': 'Компоненты 2.0', 'text': 'Запустили дизайн-системы, автолейаут и режим разработчика.'},
        {'year': '2026', 'title': 'PixelForge Cloud', 'text': 'Сегодня в продукте работает более 120 000 дизайнеров по всему миру.'},
    ]
    return render(request, 'main/about.html', {'team': team, 'timeline': timeline})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Спасибо! Сообщение отправлено — ответим в течение рабочего дня.')
            return redirect('main:contact')
    else:
        form = ContactForm()

    return render(request, 'main/contact.html', {'form': form})


def editor(request):
    """Interactive canvas editor based on the attached Figma-style mockup."""
    return render(request, 'editor.html')


@login_required
def dashboard(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            messages.success(request, f'Проект «{project.name}» создан. Откройте его в редакторе.')
            return redirect('main:dashboard')
    else:
        form = ProjectForm()

    projects = request.user.projects.all()
    return render(request, 'main/dashboard.html', {'projects': projects, 'form': form})


@login_required
@require_POST
def delete_project(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)
    name = project.name
    project.delete()
    messages.info(request, f'Проект «{name}» удалён.')
    return redirect('main:dashboard')


def register(request):
    if request.user.is_authenticated:
        return redirect('main:dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Добро пожаловать в PixelForge! Аккаунт создан.')
            return redirect('main:dashboard')
    else:
        form = RegisterForm()

    return render(request, 'registration/register.html', {'form': form})


def page_not_found(request, exception):
    return render(request, '404.html', status=404)

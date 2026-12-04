from django.db import migrations


TEMPLATES = [
    {
        'slug': 'jungle-runner',
        'title': 'Jungle Runner',
        'subtitle': 'Игровой UI-кит для раннера: HUD, меню и карточки уровней.',
        'description': 'Полный набор экранов для мобильной игры-раннера. Внутри — главное меню, HUD с жизнями и монетами, экран выбора уровня, магазин скинов и экран победы. Все элементы собраны на компонентах с вариантами состояний, поэтому новый уровень собирается за пару минут.',
        'category': 'game',
        'accent': '#2bb673',
        'accent_secondary': '#9de3c2',
        'tags': 'Игра, Мобильный, HUD, Компоненты',
        'is_featured': True,
        'order': 1,
    },
    {
        'slug': 'pulse-analytics',
        'title': 'Pulse Analytics',
        'subtitle': 'Тёмный дашборд для SaaS-аналитики с живыми графиками.',
        'description': 'Аналитический дашборд для продуктовой команды: метрики удержания, выручка, воронка и когорты. В шаблоне есть светлая и тёмная темы, адаптивная сетка виджетов и готовые компоненты графиков, которые легко привязать к реальным данным.',
        'category': 'dashboard',
        'accent': '#18a0fb',
        'accent_secondary': '#7c5cff',
        'tags': 'SaaS, Дашборд, Графики, Тёмная тема',
        'is_featured': True,
        'order': 2,
    },
    {
        'slug': 'nova-commerce',
        'title': 'Nova Commerce',
        'subtitle': 'Современный магазин: каталог, карточка товара и корзина.',
        'description': 'E-commerce шаблон для бренда одежды. Внутри — главная страница с коллекциями, каталог с фильтрами, карточка товара с галереей, корзина и чекаут. Акцент на крупной типографике, воздуха вокруг товара и понятном пути к покупке.',
        'category': 'ecommerce',
        'accent': '#ff8a3d',
        'accent_secondary': '#ffd166',
        'tags': 'Магазин, Лендинг, Карточка товара, Чекаут',
        'is_featured': True,
        'order': 3,
    },
    {
        'slug': 'aurora-travel',
        'title': 'Aurora Travel',
        'subtitle': 'Лендинг туристического сервиса с атмосферными историями.',
        'description': 'Промо-страница для сервиса путешествий: hero с большим визуалом, направления, отзывы, форма подписки и блок с гидом. Много воздуха, мягкие градиенты и крупные заголовки — шаблон хорошо подходит для сторителлинга и запуска нового направления.',
        'category': 'landing',
        'accent': '#7c5cff',
        'accent_secondary': '#47b5ff',
        'tags': 'Лендинг, Путешествия, Промо, Hero',
        'is_featured': False,
        'order': 4,
    },
    {
        'slug': 'pong-arcade',
        'title': 'Pong Arcade',
        'subtitle': 'Ретро-игра и экран лидеров в неоновой стилистике.',
        'description': 'Игровой шаблон в духе аркадных автоматов: экран старта, игровое поле, пауза и таблица рекордов. Неоновые акценты и пиксельная типографика создают узнаваемое настроение, а компоненты легко перекрашиваются под другой жанр.',
        'category': 'game',
        'accent': '#ff5d9e',
        'accent_secondary': '#7c5cff',
        'tags': 'Игра, Ретро, Аркада, Лидерборд',
        'is_featured': False,
        'order': 5,
    },
    {
        'slug': 'saas-starter',
        'title': 'SaaS Starter',
        'subtitle': 'Лендинг и онбординг для нового SaaS-продукта.',
        'description': 'Готовая воронка для запуска SaaS: лендинг с ценностью продукта, социальные доказательства, тарифы, FAQ и экраны регистрации. Всё построено на дизайн-токенах, поэтому брендирование занимает минуты, а не дни.',
        'category': 'landing',
        'accent': '#18a0fb',
        'accent_secondary': '#2bb673',
        'tags': 'SaaS, Лендинг, Онбординг, Тарифы',
        'is_featured': False,
        'order': 6,
    },
    {
        'slug': 'orbit-mobile',
        'title': 'Orbit Mobile',
        'subtitle': 'Мобильное приложение для управления задачами и фокусом.',
        'description': 'Комплект из 12 экранов для мобильного планировщика: сегодня, входящие, проекты, фокус-режим и настройки. Крупные тач-зоны, нижняя навигация и аккуратная иерархия текста — шаблон готов к передаче в разработку.',
        'category': 'mobile',
        'accent': '#2bb673',
        'accent_secondary': '#18a0fb',
        'tags': 'Мобильный, Продуктивность, iOS, Android',
        'is_featured': False,
        'order': 7,
    },
    {
        'slug': 'studio-portfolio',
        'title': 'Studio Portfolio',
        'subtitle': 'Портфолио дизайн-студии с акцентом на кейсы.',
        'description': 'Сдержанное портфолио для студии или фрилансера: крупная типографика, сетка проектов, страница кейса и контакты. Шаблон легко адаптируется под личный бренд и не перетягивает внимание с работ.',
        'category': 'portfolio',
        'accent': '#e8e8e8',
        'accent_secondary': '#8b96a9',
        'tags': 'Портфолио, Студия, Кейсы, Минимализм',
        'is_featured': False,
        'order': 8,
    },
]


def seed_templates(apps, schema_editor):
    DesignTemplate = apps.get_model('main', 'DesignTemplate')
    for data in TEMPLATES:
        DesignTemplate.objects.update_or_create(slug=data['slug'], defaults=data)


def remove_templates(apps, schema_editor):
    DesignTemplate = apps.get_model('main', 'DesignTemplate')
    DesignTemplate.objects.filter(slug__in=[item['slug'] for item in TEMPLATES]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ('main', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(seed_templates, remove_templates),
    ]

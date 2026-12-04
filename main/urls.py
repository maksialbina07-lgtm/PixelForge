from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home, name='home'),
    path('features/', views.features, name='features'),
    path('templates/', views.templates, name='templates'),
    path('templates/<slug:slug>/', views.template_detail, name='template_detail'),
    path('pricing/', views.pricing, name='pricing'),
    path('blog/', views.blog, name='blog'),
    path('blog/<slug:slug>/', views.article_detail, name='article_detail'),
    path('legal/', views.legal, name='legal'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('editor/', views.editor, name='editor'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/projects/<int:pk>/delete/', views.delete_project, name='delete_project'),
    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html',
            redirect_authenticated_user=True,
        ),
        name='login',
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', views.register, name='register'),
]

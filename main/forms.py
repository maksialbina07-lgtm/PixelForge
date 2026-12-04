from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import ContactMessage, Project


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'topic', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Как вас зовут?'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@studio.ru'}),
            'topic': forms.Select(
                choices=[
                    ('', 'Выберите тему'),
                    ('Продукт', 'Вопрос о продукте'),
                    ('Тарифы', 'Тарифы и оплата'),
                    ('Партнёрство', 'Партнёрство'),
                    ('Другое', 'Другое'),
                ]
            ),
            'message': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Расскажите о вашей задаче…'}),
        }


class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['name']
        widgets = {
            'name': forms.TextInput(
                attrs={'placeholder': 'Например, «Редизайн лендинга»', 'autocomplete': 'off'}
            ),
        }


class RegisterForm(UserCreationForm):
    email = forms.EmailField(label='Email', widget=forms.EmailInput(attrs={'placeholder': 'you@studio.ru'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']
        labels = {
            'username': 'Имя пользователя',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['username'].widget.attrs.update({'placeholder': 'yourname', 'autocomplete': 'username'})
        self.fields['password1'].widget.attrs.update({'placeholder': 'Минимум 8 символов'})
        self.fields['password2'].widget.attrs.update({'placeholder': 'Повторите пароль'})
        self.fields['username'].help_text = ''
        self.fields['password1'].help_text = ''
        self.fields['password2'].help_text = ''

    def clean_email(self):
        email = self.cleaned_data['email'].lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Пользователь с таким email уже зарегистрирован.')
        return email

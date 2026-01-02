from django import forms
from django.contrib.auth import get_user_model

from src.user.models import Account



class LoginUserForm(forms.Form):
    email = forms.CharField(
        label="E-mail",
        widget=forms.TextInput(attrs={'class': 'form-input'})
    )
    password = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(attrs={'class': 'form-input'})
    )

class RegisterUser(forms.ModelForm):
    password1 = forms.CharField(label="Пароль", widget=forms.PasswordInput())
    password2 = forms.CharField(label="Пароль ещё раз", widget=forms.PasswordInput())

    class Meta:
        model = Account
        fields = ['nickname', 'email', 'first_name', 'last_name', 'phone']
        labels = {
            'nickname': 'nickname',
            'first_name': 'Имя',
            'last_name': 'Фамилия',
        }

    def clean_password2(self):
        cd = self.cleaned_data
        if cd['password1'] != cd['password2']:
            raise forms.ValidationError("Пароли не совпадают")
        return cd['password1']

    def clean_email(self):
        email = self.cleaned_data['email']
        if Account.objects.filter(email = email).exists():
            raise forms.ValidationError("Такой user уже существует")
        return email


class ProfileUserForm(forms.ModelForm):
    password_confirm = forms.CharField(
        label='Повторить пароль',
        widget=forms.PasswordInput(attrs={'class': 'form-input'}),
        required=False
    )

    class Meta:
        model = Account
        fields = ['nickname', 'email', 'first_name', 'last_name', 'phone', 'gender', 'card_number', 'city', 'created_at', 'password']
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'nickname': 'Псевдоним',
            'email': 'Е-mail',
            'address': 'Адресс',
            'password': 'Пароль',
            'card_number': 'Номер карточки',
            'gender': 'Пол',
            'phone': 'Телефон',
            'created_at': 'Дата рождения',
            'city': 'Город',
        }
        widgets = {
            'nickname': forms.TextInput(attrs={'class': 'form-input'}),
            'first_name': forms.TextInput(attrs={'class': 'form-input'}),
            'last_name': forms.TextInput(attrs={'class': 'form-input'}),
            'email': forms.TextInput(attrs={'class': 'form-input'}),
            'phone': forms.TextInput(attrs={'class': 'form-input'}),
            'address': forms.TextInput(attrs={'class': 'form-input'}),
            'password': forms.PasswordInput(attrs={'class': 'form-input'}),
            'card_number': forms.TextInput(attrs={'class': 'form-input'}),
            'gender': forms.Select(attrs={'class': 'form-input'}),
            'city': forms.TextInput(attrs={'class': 'form-input'}),
            'birthday': forms.DateInput(attrs={'class': 'form-input'}),
            'created_at': forms.DateInput(attrs={'class': 'form-input'}),
        }

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        password_confirm = cleaned_data.get('password_confirm')

        if password or password_confirm:
            if password != password_confirm:
                raise forms.ValidationError("Пароли не совпадают")
        return cleaned_data
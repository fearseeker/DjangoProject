from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from src.user.models import Account



class LoginUserForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(label="Пароль", widget=forms.PasswordInput)

class RegisterUser(UserCreationForm):
    birth_day = forms.DateField(label="День рождения", required=True, widget=forms.DateInput(attrs={'type': 'date'}))
    class Meta:
        model = Account
        fields = ('email', 'nickname', 'first_name', 'last_name', 'phone', 'city', 'gender', 'birth_day')

    def clean_email(self):
        email = self.cleaned_data['email']
        if Account.objects.filter(email = email).exists():
            raise forms.ValidationError("Такой user уже существует")
        return email


class ProfileUserForm(UserChangeForm):

    password1 = forms.CharField(
        label="Новый пароль",
        required=False,
        widget=forms.PasswordInput
    )
    password2 = forms.CharField(
        label="Повторите пароль",
        required=False,
        widget=forms.PasswordInput
    )

    class Meta:
        model = Account
        fields = ('email', 'nickname', 'first_name', 'last_name', 'phone', 'city', 'gender', 'birth_day')

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password1')
        p2 = cleaned_data.get('password2')

        if p1 or p2:
            if p1 != p2:
                raise forms.ValidationError("Пароли не совпадают")

        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)

        password = self.cleaned_data.get('password1')
        if password:
            user.set_password(password)

        if commit:
            user.save()
        return user
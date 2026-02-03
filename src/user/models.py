from django.contrib.auth.base_user import BaseUserManager
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone



class CustomUserManager(BaseUserManager):
    use_in_migrations = True

    def create_user(self, email, password=None, **extra_fields):
        if not email:
            raise ValueError('Email обязателен')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser должен иметь is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser должен иметь is_superuser=True.')

        return self.create_user(email, password, **extra_fields)


class Account(AbstractUser):
    username = None

    email = models.EmailField(unique=True, db_index=True)
    phone = models.CharField(max_length=20, blank=True, unique=True, null=True)

    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),
        ('O', 'Другой'),
        ('N', 'Не указан'),
    ]
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
        default='N',
        blank=True,
        null=True
    )

    card_number = models.CharField(max_length=32, blank=True)
    city = models.CharField(max_length=50, default='Unknown')
    nickname = models.CharField(max_length=50, default='Unknown')
    birth_day = models.DateField(blank=True, null=True, verbose_name='Дата рождения')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []
    objects = CustomUserManager()

    def __str__(self):
        return self.email




class Mailing(models.Model):
    html = models.FileField(upload_to='mailing/html/',
        verbose_name= 'HTML файл для отправки',
        blank = True, null=True)
    data = models.DateTimeField(verbose_name='Дата отправки')

    def __str__(self):
        if self.data:
            return f'Рассылка от {self.data}'
        return 'Рассылка без даты'
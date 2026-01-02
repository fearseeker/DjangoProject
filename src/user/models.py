from django.db import models
from django.utils import timezone

class Account(models.Model):
    email = models.EmailField(unique=True, db_index=True)
    phone = models.TextField(blank=True, unique=True)
    password = models.CharField(max_length=50, blank=False, default=" ")
    is_active = models.BooleanField(default=True)
    created_at = models.DateField(null=True, blank=True, verbose_name='Дата рождения')
    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),
        ('O', 'Другой'),
        ('N', 'Не указан'),
    ]
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES,
        default='N', blank = True, null=True)
    card_number = models.CharField(blank=True)
    first_name = models.CharField(blank=False, max_length=50,
            default='Anonim')
    last_name = models.CharField(blank=False, max_length=50,
            default='Anonim')
    city = models.CharField(blank=False, max_length=50,
            default='Unknown')
    nickname = models.CharField(blank=False, max_length=50,
            default='Unknown')

    def __str__(self):
        return f'{self.nickname} - {self.email}'


class Mailing(models.Model):
    html = models.FileField(upload_to='mailing/html/',
        verbose_name= 'HTML файл для отправки',
        blank = True, null=True)
    data = models.DateTimeField(verbose_name='Дата отправки')

    def __str__(self):
        if self.data:
            return f'Рассылка от {self.data}'
        return 'Рассылка без даты'
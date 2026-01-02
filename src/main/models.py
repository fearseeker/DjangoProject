from django.db import models


class Schedule(models.Model):
    movie = models.ForeignKey('cms.Movie', on_delete=models.CASCADE)
    hall = models.ForeignKey('cms.Hall', on_delete=models.CASCADE)
    start = models.DateTimeField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    format = models.CharField(max_length=10, default='2D')

    def __str__(self):
        return f'{self.movie.title} - {self.hall.title}'


class Booking(models.Model):
    schedule = models.ForeignKey('main.Schedule', on_delete=models.CASCADE)
    user = models.ForeignKey('user.Account', on_delete=models.CASCADE,
        related_name='bookings')
    is_pay = models.BooleanField(default=False)
    row = models.IntegerField(default=0)
    seat = models.IntegerField(default=0)

    def __str__(self):
        return f'{self.schedule.movie.title} - {self.user.username} - {self.user.email}'


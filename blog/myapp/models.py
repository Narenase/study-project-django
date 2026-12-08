from django.core.mail import mailers
from django.db import models

class Reviews(models.Model):
    name = models.CharField(
        blank=False,
        max_length=30,
        verbose_name="ФИО: "
    )
    email = models.EmailField(
        blank=False,
        max_length=30,
        verbose_name="E-mail: "
    )
    text = models.TextField(
        blank=False,
        max_length=200,
        verbose_name="Текст отзыва: "
    )
    is_approved = models.BooleanField(
        default=False,
        verbose_name="Проверено"
    )

    def __str__(self):
        return f'{self.name} - {self.email}'

# Create your models here.

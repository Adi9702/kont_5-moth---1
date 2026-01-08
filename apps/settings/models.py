from django.db import models

# Create your models here.
class Author(models.Model):
    full_name = models.CharField(
        max_length=155,
        verbose_name='Полное имя'
    )
    birth_year = models.CharField(
        max_length=155,
        verbose_name='Год рождения'
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Автор'
        verbose_name_plural = 'Авторы'

class Book(models.Model):
    title = models.CharField(
        max_length=155,
        verbose_name='Заголовок'
    )
    year = models.CharField(
        max_length=155,
        verbose_name='Год выпуска'
    )
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    
    price = models.DecimalField(
        max_digits=10, decimal_places=2,
        verbose_name='Цена'
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Книга'
        verbose_name_plural = 'Книги'
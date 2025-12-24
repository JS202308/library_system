from django.db import models

from Author.models import Author

# Create your models here.


class Book(models.Model):
    author = models.ForeignKey('Author.Author', on_delete=models.SET_NULL, null=True, blank=True)
    title = models.CharField(max_length=20, verbose_name="Назва книги")
    isbn = models.CharField(max_length=15, unique=True, verbose_name="ISBN")
    pages = models.IntegerField(verbose_name="Кількість сторінок")
    create_at = models.DateTimeField(auto_now_add=True)
    is_available = models.BooleanField(default=True, verbose_name="Доступна")

    def __str__(self):
        return f"{self.title} - {self.author.last_name if self.author else 'Без автора'}"
    
    
    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"
        ordering = ['-create_at']
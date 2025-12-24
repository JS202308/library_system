from django.db import models

from Reader.models import Reader
from Book.models import Book
# Create your models here.

class Loan(models.Model):
    reader = models.ForeignKey('Reader.Reader', on_delete=models.CASCADE, verbose_name="Читач")
    book = models.ForeignKey('Book.Book', on_delete=models.CASCADE, verbose_name="Книга")
    loan_date = models.DateField(auto_now_add=True, verbose_name="Дата позики")
    return_date = models.DateField(blank=True, null=True, verbose_name="Дата повернення")

    def __str__(self):
        return f"{self.reader} → {self.book}"

    class Meta:
        verbose_name = "Позика"
        verbose_name_plural = "Позики"
        ordering = ['-loan_date']
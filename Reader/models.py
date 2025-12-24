from django.db import models

# from Book.models import Book
# from Loan.models import Loan
# Create your models here.

class Reader(models.Model):
    first_name = models.CharField(max_length=20,  verbose_name="Ім'я читача")
    last_name = models.CharField(max_length=20,  verbose_name="Призвіще читача")
    email = models.CharField(max_length=30, unique=True, verbose_name="Email")
    age = models.IntegerField()
    books = models.ManyToManyField('Book.Book', through='Loan.Loan', verbose_name="Книги")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    class Meta:
        verbose_name = "Читач"
        verbose_name_plural = "Читачі"
        ordering = ['first_name']
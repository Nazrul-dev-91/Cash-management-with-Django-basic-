from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    pass

    def __str__(self):
        return self.username

class AddCash(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    source = models.CharField(max_length=100, null=True, blank=True)
    datetime = models.DateTimeField(null=True, blank=True)
    amount = models.FloatField(default=0.0)
    description = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"Cash: {self.source} - {self.amount}"

class Expense(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    description = models.TextField(null=True, blank=True)
    amount = models.FloatField(default=0.0)
    datetime = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        desc = self.description[:20] if self.description else "No Description"
        return f"Expense: {desc} - {self.amount}"

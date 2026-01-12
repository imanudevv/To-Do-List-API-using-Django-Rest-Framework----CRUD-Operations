from django.db import models

# Create your models here.

class ToDo(models.model):
    Title = models.charField(max_length=100, blank=False)
    Description = models.TextField(blank=True)
    Date = models.DateField(blank=False)
    completed  models.BooleanField(default=False)

    def __str__(self):
        return self.Title

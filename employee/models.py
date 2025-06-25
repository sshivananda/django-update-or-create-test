from django.db import models


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('email',)

    def __str__(self):
        return f"{self.name} ({self.email})"

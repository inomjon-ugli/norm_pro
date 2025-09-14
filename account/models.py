from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):
    
    class Role(models.TextChoices):
        USER = "user", "User"
        ADMIN = "admin", "Admin"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.USER
    )

    def is_admin(self):
        return self.role == self.Role.ADMIN
    def is_user(self):
        return self.role == self.Role.USER

    def __str__(self):
        return f"{self.username} ({self.role})"

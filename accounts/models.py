from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models


class CustomUser(AbstractUser):

    ROLE_CHOICES = (
        ('resident', 'Resident'),
        ('owner', 'Owner'),
        ('staff', 'Staff'),
        ('admin', 'Admin'),
    )

    phone = models.CharField(max_length=15)
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='resident'
    )

    def __str__(self):
        return self.username
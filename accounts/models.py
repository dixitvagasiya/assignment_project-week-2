from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Customer account: name, email, password and contact number."""

    email = models.EmailField("email address", unique=True)
    contact_number = models.CharField(max_length=15, blank=True)

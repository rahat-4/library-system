import uuid

from django.db import models
from django.contrib.auth.models import AbstractUser


class Author(AbstractUser):
    uid = models.UUIDField(
        db_index=True, unique=True, default=uuid.uuid4, editable=False
    )
    name = models.CharField(max_length=100)
    date_of_birth = models.DateField(null=True, blank=True)
    bio = models.TextField(blank=True, null=True)
    username = models.CharField(max_length=150, unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.username:
            self.username = str(self.uid)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Book(models.Model):
    uid = models.UUIDField(
        db_index=True, unique=True, default=uuid.uuid4, editable=False
    )
    title = models.CharField(max_length=200)
    published_date = models.DateField()
    genre = models.CharField(max_length=100)
    is_archived = models.BooleanField(default=False)

    # FK
    author = models.ForeignKey(Author, on_delete=models.CASCADE)

    def __str__(self):
        return self.title

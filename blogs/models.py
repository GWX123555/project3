from django.conf import settings
from django.db import models


class BlogPost(models.Model):
    """One article written by a registered user."""

    title = models.CharField(max_length=200)
    text = models.TextField()
    date_added = models.DateTimeField(auto_now_add=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        ordering = ['-date_added']

    def __str__(self):
        return f'{self.title} ({self.date_added:%Y-%m-%d})'

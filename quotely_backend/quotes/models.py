from django.db import models
from django.contrib.auth.models import User
class Quote(models.Model):
    text = models.TextField()
    author = models.CharField(max_length=100, blank=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='quotes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        preview = (self.text[:27] + '…') if len(self.text) > 30 else self.text
        return f'"{preview}" — {self.author or "Unknown"}'

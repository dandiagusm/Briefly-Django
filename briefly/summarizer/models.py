from django.db import models

class ArticleSummary(models.Model):
    url = models.URLField(blank=True)
    text = models.TextField()
    summary = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


from django.db import models


class ScanHistory(models.Model):

    RESULT_CHOICES = [
        ('Phishing', 'Phishing'),
        ('Legitimate', 'Legitimate'),
    ]

    url = models.URLField(max_length=2048)
    result = models.CharField(
        max_length=20,
        choices=RESULT_CHOICES
    )
    confidence = models.FloatField(default=0.0)
    scanned_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.url} - {self.result}"

    class Meta:
        ordering = ['-scanned_at']
        verbose_name = "Scan History"
        verbose_name_plural = "Scan Histories"

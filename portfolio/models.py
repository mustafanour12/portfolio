from django.db import models


class ContactMessage(models.Model):
    """Stores contact form submissions sent from the portfolio page."""

    sender_name = models.CharField(max_length=120)
    sender_email = models.EmailField()
    subject = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self) -> str:
        return f"{self.sender_name} ({self.sender_email})"

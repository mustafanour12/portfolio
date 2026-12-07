import json

from django.test import TestCase
from django.urls import reverse

from .models import ContactMessage


class PortfolioViewsTests(TestCase):
    """Tests for the portfolio page and contact endpoint."""

    def test_home_page_renders_profile_and_sections(self):
        response = self.client.get(reverse("portfolio:home"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Mostafa Nour Eldin Abdel Wasea")
        self.assertContains(response, "https://www.instagram.com/mustafa_nowr")
        self.assertContains(response, "portfolio/images/avatar.jpg")

    def test_send_message_success(self):
        response = self.client.post(
            reverse("portfolio:send_message"),
            data=json.dumps(
                {
                    "name": "أحمد",
                    "email": "ahmed@example.com",
                    "subject": "مشروع جديد",
                    "message": "أهلاً مصطفى، حابب نتعاون.",
                }
            ),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["ok"])
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_send_message_rejects_missing_fields(self):
        response = self.client.post(
            reverse("portfolio:send_message"),
            data=json.dumps({"name": "", "email": "a@b.com", "message": "hi"}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["ok"])

    def test_send_message_rejects_invalid_email(self):
        response = self.client.post(
            reverse("portfolio:send_message"),
            data=json.dumps({"name": "Ali", "email": "not-an-email", "message": "hi"}),
            content_type="application/json",
        )
        self.assertEqual(response.status_code, 400)
        self.assertFalse(response.json()["ok"])

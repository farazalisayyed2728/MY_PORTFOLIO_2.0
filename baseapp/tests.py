from django.test import TestCase
from django.urls import reverse


class PortfolioPageTests(TestCase):
    def test_projects_match_resume(self):
        response = self.client.get(reverse("home"))

        self.assertContains(response, "JobHunt: AI Job-Search Agent")
        self.assertContains(response, "VoteSphere: Election-Management Platform")
        self.assertNotContains(response, "Study Tracker")
        self.assertNotContains(response, "Contact Book")

    def test_resume_download_returns_pdf_attachment(self):
        response = self.client.get(reverse("resume"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertIn("attachment;", response["Content-Disposition"])
        self.assertIn("Faraz_Ali_Resume_BEST.pdf", response["Content-Disposition"])
        self.assertEqual(b"".join(response.streaming_content)[:5], b"%PDF-")

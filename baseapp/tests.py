from django.test import TestCase
from django.urls import reverse


class PortfolioPageTests(TestCase):
    def test_projects_match_resume(self):
        response = self.client.get(reverse("home"))

        self.assertContains(response, "JobHunt: AI Job-Search Agent")
        self.assertContains(response, "VoteSphere: Election-Management Platform")
        self.assertContains(response, "LLM-Powered AI Portfolio")
        self.assertContains(response, "Nov 2026 – Dec 2026")
        self.assertContains(response, "skills, technical expertise,")
        self.assertContains(response, "Data Structures &amp; Algorithms")
        self.assertContains(response, "High-Level Design")
        self.assertContains(response, "Core HTML &amp; CSS")
        self.assertNotContains(response, "Bootstrap")
        self.assertContains(
            response,
            "https://personal-job-search-agent-9l7d-ewsmzzv1t-solo-ebd0.vercel.app/",
        )
        self.assertContains(
            response,
            "https://online-voting-system-project-d3vp8a0xz-solo-ebd0.vercel.app/login/?next=/",
        )
        self.assertContains(
            response,
            "https://github.com/farazalisayyed2728/LLM-Powered-AI-Portfolio-",
        )
        self.assertContains(
            response,
            "https://llm-powered-ai-portfolio-production.up.railway.app/",
        )
        self.assertContains(response, "More about this project")
        self.assertNotContains(response, "Study Tracker")
        self.assertNotContains(response, "Contact Book")

    def test_resume_download_returns_pdf_attachment(self):
        response = self.client.get(reverse("resume"))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response["Content-Type"], "application/pdf")
        self.assertIn("attachment;", response["Content-Disposition"])
        self.assertIn("Faraz_Ali_Resume_BEST.pdf", response["Content-Disposition"])
        self.assertEqual(b"".join(response.streaming_content)[:5], b"%PDF-")

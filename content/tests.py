from django.contrib.staticfiles import finders
from django.test import TestCase
from django.urls import reverse

PAGES = [
    "content:home", "content:services", "content:pricing", "content:contact",
    "orders:submit", "accounts:register", "accounts:login",
]


class PageTests(TestCase):
    def test_pages_open_with_shared_layout(self):
        for name in PAGES:
            with self.subTest(name=name):
                response = self.client.get(reverse(name))
                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, "includes/navbar.html")
                self.assertTemplateUsed(response, "includes/footer.html")

    def test_home_links(self):
        response = self.client.get(reverse("content:home"))
        for name in PAGES:
            self.assertContains(response, f'href="{reverse(name)}"')

    def test_static_files_exist(self):
        for path in ["css/style.css", "js/main.js", "images/logo.svg", "images/banner.svg"]:
            self.assertIsNotNone(finders.find(path), path)

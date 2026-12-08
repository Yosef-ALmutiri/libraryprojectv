from django.test import TestCase
from django.urls import reverse

from .models import Book


class BookPagesTests(TestCase):
    def setUp(self):
        self.book = Book.objects.create(title="Django for Beginners", author="W. Vincent", price=120, edition=3)

    def test_home_page_loads(self):
        response = self.client.get(reverse("books.index"))
        self.assertEqual(response.status_code, 200)

    def test_list_books_shows_book(self):
        response = self.client.get(reverse("listbooks"))
        self.assertContains(response, "Django for Beginners")

    def test_search_by_title(self):
        response = self.client.post(reverse("books.search"), {"keyword": "machine", "option1": "on"})
        self.assertContains(response, "The Hundred-Page Machine Learning Book")

    def test_search_without_keyword_does_not_crash(self):
        response = self.client.post(reverse("books.search"), {})
        self.assertEqual(response.status_code, 200)

    def test_add_book(self):
        self.client.post(reverse("addbook"), {"title": "New Book", "author": "Someone", "price": "50", "edition": "1"})
        self.assertTrue(Book.objects.filter(title="New Book").exists())

    def test_add_book_with_empty_price_uses_default(self):
        self.client.post(reverse("addbook"), {"title": "No Price", "author": "Someone", "price": "", "edition": ""})
        book = Book.objects.get(title="No Price")
        self.assertEqual(book.price, 0)
        self.assertEqual(book.edition, 1)

    def test_edit_book_with_model_form(self):
        self.client.post(reverse("editbook2", args=[self.book.id]),
                         {"title": "Django for Professionals", "author": "W. Vincent", "price": 150, "edition": 4})
        self.book.refresh_from_db()
        self.assertEqual(self.book.title, "Django for Professionals")

    def test_delete_book(self):
        self.client.get(reverse("deletebook", args=[self.book.id]))
        self.assertFalse(Book.objects.filter(id=self.book.id).exists())

    def test_missing_book_returns_404(self):
        for name in ("editbook", "editbook2", "deletebook", "deletebook2"):
            response = self.client.get(reverse(name, args=[99999]))
            self.assertEqual(response.status_code, 404, name)

    def test_complex_query_filters(self):
        Book.objects.create(title="Pride and Prejudice", author="J. Austen", price=150, edition=2)
        Book.objects.create(title="Cheap and Old", author="X", price=20, edition=2)
        response = self.client.get(reverse("books.complex_query"))
        self.assertContains(response, "Pride and Prejudice")
        self.assertNotContains(response, "Cheap and Old")

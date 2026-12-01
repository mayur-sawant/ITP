from django.test import TestCase
from django.urls import reverse


class BookUrlTests(TestCase):
    def test_remove_url_accepts_book_id(self):
        url = reverse('remove_book', args=[1])
        self.assertEqual(url, '/remove/1/')

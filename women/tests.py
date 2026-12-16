from rest_framework.test import APITestCase

from .models import Category, Women


class WomenAPITests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        cls.category = Category.objects.create(name='Классика')
        cls.women = Women.objects.create(
            title='Анна',
            content='Текст записи',
            cat=cls.category,
        )

    def test_list_returns_json_with_title_and_category_id(self):
        response = self.client.get('/api/v1/womenlist/')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/json')
        data = response.json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['title'], 'Анна')
        self.assertEqual(data[0]['cat_id'], self.category.pk)

    def test_endpoint_is_read_only(self):
        response = self.client.post('/api/v1/womenlist/', {'title': 'Новая'})
        self.assertEqual(response.status_code, 405)
        self.assertEqual(Women.objects.count(), 1)

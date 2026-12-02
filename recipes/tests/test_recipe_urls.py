from django.http import response
from django.test import TestCase
from django.urls import reverse, resolve
from recipes import views


class RecipeURLsTest(TestCase):
    def test_recipe_home_url_is_correct(self):
        url = reverse('recipes:home') # se a url da home esta correta
        self.assertEqual(url, '/')
    
    def test_recipe_category_url_is_correct(self):
        url = reverse('recipes:category', kwargs={'category_id': 1})
        self.assertEqual(url, '/recipes/category/1/') # se a url de recipes esta correta

    def test_recipe_detail_url_is_correct(self):
        url = reverse('recipes:recipe', kwargs={'id': 1})
        self.assertEqual(url, '/recipes/1/')

    def test_recipe_search_url_is_correct(self):
        url = reverse('recipes:search')
        self.assertEqual(url, '/recipes/search/')
        
    def test_search_term_view_url_validation(self):
        view = resolve(reverse('recipes:search'))
        self.assertIs(view.func, views.search)
        
    def test_view_empty_search_term_and_correct_status_code_404(self):
        url = reverse('recipes:search')
        response = self.client.get(url, data={'q': ''})
        self.assertEqual(response.status_code, 404)
    
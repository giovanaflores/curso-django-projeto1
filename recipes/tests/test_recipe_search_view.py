from django.urls import reverse, resolve
from recipes import views
from .test_recipe_base import RecipeTestBase 

class RecipeSearchViewTest(RecipeTestBase):
    def test_view_search_term_success(self):
        title = 'Teste de busca'
        recipe = self.make_recipe(title=title)
        url = reverse('recipes:search') + '?q=Teste de Busca'
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'recipes/pages/search.html')
        self.assertIn(title, response.content.decode('utf-8'))
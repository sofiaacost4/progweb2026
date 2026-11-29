from django.test import TestCase, Client
from django.urls import reverse
from loja.models import Produto, Categoria, Fabricante


class ProdutoViewTestClass(TestCase):

    def setUp(self):
        categoria = Categoria.objects.create(Categoria='Eletrônicos')
        fabricante = Fabricante.objects.create(Fabricante='Samsung')

        self.produto = Produto.objects.create(
            Produto='Smartphone Galaxy',
            preco=1500.00,
            categoria=categoria,
            fabricante=fabricante
        )
        self.client = Client()

    def test_list_produto_view(self):
        response = self.client.get(reverse('produto'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smartphone Galaxy')

    def test_details_produto_view(self):
        response = self.client.get(reverse('details_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 200)

    def test_create_produto_view_get(self):
        response = self.client.get(reverse('create_produto'))
        self.assertEqual(response.status_code, 200)

    def test_edit_produto_view_get(self):
        response = self.client.get(reverse('edit_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 302)

    def test_delete_produto_view_get(self):
        response = self.client.get(reverse('delete_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 200)






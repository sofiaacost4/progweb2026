from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from django.utils import timezone
from loja.models import Produto, Categoria, Fabricante


class ProdutoViewTestClass(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='teste.unitario',
            password='123456'
        )

        self.categoria = Categoria.objects.create(Categoria='Eletrônicos')
        self.fabricante = Fabricante.objects.create(Fabricante='Samsung')

        self.produto = Produto.objects.create(
            Produto='Smartphone Galaxy',
            destaque=True,
            promocao=False,
            msgPromocao='',
            preco=1500.00,
            categoria=self.categoria,
            fabricante=self.fabricante,
            criado_em=timezone.now(),
            alterado_em=timezone.now()
        )

        self.client = Client()

    def test_list_produto_view(self):
        response = self.client.get(reverse('produto'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smartphone Galaxy')

    def test_list_produto_view_por_id(self):
        response = self.client.get(reverse('produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smartphone Galaxy')

    def test_list_produto_view_com_filtros(self):
        response = self.client.get(reverse('produto'), {
            'produto': 'Smartphone',
            'destaque': True,
            'promocao': False,
            'categoria': 'Eletrônicos',
            'fabricante': 'Samsung',
            'dias': 7
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smartphone Galaxy')

    def test_details_produto_view(self):
        response = self.client.get(reverse('details_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smartphone Galaxy')

    def test_create_produto_view_get(self):
        response = self.client.get(reverse('create_produto'))
        self.assertEqual(response.status_code, 200)

    def test_create_produto_view_post(self):
        response = self.client.post(reverse('create_produto'), {
            'Produto': 'Notebook Gamer',
            'destaque': 'on',
            'msgPromocao': 'Frete Grátis',
            'preco': '4500.00',
            'CategoriaFk': self.categoria.id,
            'FabricanteFk': self.fabricante.id
        })
        self.assertEqual(response.status_code, 302)
        novo_produto = Produto.objects.filter(Produto='Notebook Gamer').first()
        self.assertIsNotNone(novo_produto)
        self.assertTrue(novo_produto.destaque)
        self.assertFalse(novo_produto.promocao)

    def test_edit_produto_view_sem_login_redireciona(self):
        response = self.client.get(reverse('edit_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 302)

    def test_edit_produto_view_com_login(self):
        self.client.login(username='teste.unitario', password='123456')
        response = self.client.get(reverse('edit_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smartphone Galaxy')

    def test_edit_produto_postback(self):
        response = self.client.post(reverse('edit_produto_postback'), {
            'id': self.produto.id,
            'Produto': 'Smartphone Galaxy S24',
            'destaque': 'on',
            'promocao': 'on',
            'msgPromocao': 'Oferta Relâmpago',
            'CategoriaFk': self.categoria.id,
            'FabricanteFk': self.fabricante.id
        })
        self.assertEqual(response.status_code, 302)
        self.produto.refresh_from_db()
        self.assertEqual(self.produto.Produto, 'Smartphone Galaxy S24')
        self.assertTrue(self.produto.promocao)

    def test_delete_produto_view_get(self):
        response = self.client.get(reverse('delete_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Smartphone Galaxy')

    def test_delete_produto_postback(self):
        response = self.client.post(reverse('delete_produto_postback'), {
            'id': self.produto.id
        })
        self.assertEqual(response.status_code, 302)
        produto_excluido = Produto.objects.filter(id=self.produto.id).first()
        self.assertIsNone(produto_excluido)
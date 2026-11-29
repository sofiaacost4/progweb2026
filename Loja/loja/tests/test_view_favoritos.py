from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse
from loja.models import Produto, Categoria, Fabricante, Usuario, Favorito


class FavoritosViewTestClass(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(username='teste.unitario', password='123456')
        self.usuario, _ = Usuario.objects.get_or_create(user=self.user)

        categoria = Categoria.objects.create(Categoria='Eletrônicos')
        fabricante = Fabricante.objects.create(Fabricante='Samsung')
        self.produto = Produto.objects.create(
            Produto='Smartphone Galaxy',
            preco=1500.00,
            categoria=categoria,
            fabricante=fabricante
        )
        self.client = Client()

    def test_favoritar_sem_login_redireciona(self):
        response = self.client.get(reverse('favoritar_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 302)

    def test_favoritar_e_listar_favoritos_get(self):
        self.client.login(username='teste.unitario', password='123456')
        response = self.client.get(reverse('favoritar_produto', args=[self.produto.id]))
        self.assertEqual(response.status_code, 302)
        favorito_salvo = Favorito.objects.filter(usuario=self.usuario, produto=self.produto).exists()
        self.assertTrue(favorito_salvo)
        response_lista = self.client.get(reverse('favoritos'))
        self.assertEqual(response_lista.status_code, 200)
        self.assertContains(response_lista, 'Smartphone Galaxy')
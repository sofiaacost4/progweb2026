from django.test import TestCase, Client
from django.contrib.auth.models import User
from django.urls import reverse


class LoginViewTestClass(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='usuario.teste',
            email='teste@exemplo.com',
            password='Password123!'
        )
        self.client = Client()

    def test_login_page_get(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Login')
        self.assertContains(response, 'Nome de usuário')
        self.assertContains(response, 'Senha')

    def test_login_success_redirects_home(self):
        response = self.client.post(reverse('login'), {
            'username': 'usuario.teste',
            'password': 'Password123!',
        })
        self.assertRedirects(response, '/')

    def test_login_success_redirects_next(self):
        response = self.client.post(f"{reverse('login')}?next=/favoritos/", {
            'username': 'usuario.teste',
            'password': 'Password123!',
        }, follow=False)
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response['Location'], '/favoritos/')

    def test_login_invalid_credentials_shows_error(self):
        response = self.client.post(reverse('login'), {
            'username': 'usuario.teste',
            'password': 'wrong-password',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Dados de usuário incorretos')

    def test_login_authenticated_user_redirects_home(self):
        self.client.login(username='usuario.teste', password='Password123!')
        response = self.client.get(reverse('login'))
        self.assertRedirects(response, '/')

    def test_logout_redirects_to_login(self):
        self.client.login(username='usuario.teste', password='Password123!')
        response = self.client.get(reverse('logout'))
        self.assertRedirects(response, '/login')

    def test_register_duplicate_username_shows_error(self):
        response = self.client.post(reverse('register'), {
            'username': 'usuario.teste',
            'email': 'outro@exemplo.com',
            'password': 'Password123!',
        })
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Já existe um usuário com este username!')

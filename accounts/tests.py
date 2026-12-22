from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from accounts.models import Profile

class RegistrationTests(TestCase):

    def test_registration_creates_profile(self):
        response = self.client.post(
            reverse('register'),
            {
                'username': 'testuser',
                'email': 'test@example.com',
                'password1': 'testpassword',
                'password2': 'testpassword'
            }
        )
        self.assertEqual(response.status_code, 302)

        user = User.objects.get(username='testuser')

        self.assertEqual(user.email, 'test@example.com')
        self.assertTrue(
            Profile.objects.filter(user=user).exists()
        )

    def test_duplicate_username_is_rejected(self):
        User.objects.create_user(
            username='testuser',
            password='testpassword'
        )
        response = self.client.post(
            reverse('register'),
            {
                'username': 'testuser',
                'email': 'test2@example.com',
                'password1': 'testpassword',
                'password2': 'testpassword'
            }
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            User.objects.filter(username='testuser').count(),
            1
        )


class ProfileTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='profileuser',
            password='StrongTestPass123!'
        )
        self.profile = Profile.objects.create(
            user=self.user,
            bio='Original bio'
        )

    def test_user_profile_is_accessible(self):
        response = self.client.get(
            reverse('profile', args=[self.user.username])
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Original bio')

    def test_authenticated_user_can_edit_profile(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('edit_profile'),
            {'bio': 'Updated bio'}
        )

        self.assertEqual(response.status_code, 302)

        self.profile.refresh_from_db()
        self.assertEqual(self.profile.bio, 'Updated bio')

    def test_unauthenticated_user_cannot_edit_profile(self):
        response = self.client.post(
            reverse('edit_profile'),
            {'bio': 'Unauthorized change'}
        )

        self.assertEqual(response.status_code, 302)

        self.profile.refresh_from_db()
        self.assertEqual(self.profile.bio, 'Original bio')


class LoginTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='loginuser',
            password='StrongTestPass123!'
        )

    def test_user_can_login_with_valid_credentials(self):
        response = self.client.post(
            reverse('login'),
            {
                'username': 'loginuser',
                'password': 'StrongTestPass123!'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            response.wsgi_request.user.is_authenticated
        )

    def test_login_rejects_invalid_credentials(self):
        response = self.client.post(
            reverse('login'),
            {
                'username': 'loginuser',
                'password': 'WrongPassword123!'
            }
        )

        self.assertEqual(response.status_code, 200)
        self.assertFalse(
            response.wsgi_request.user.is_authenticated
        )


class LogoutTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='logoutuser',
            password='StrongTestPass123!'
        )

    def test_authenticated_user_can_logout(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('logout')
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            response.wsgi_request.user.is_authenticated
        )

    def test_get_request_cannot_logout(self):
        self.client.force_login(self.user)

        response = self.client.get(
            reverse('logout')
        )

        self.assertEqual(response.status_code, 405)
        self.assertTrue(
            response.wsgi_request.user.is_authenticated
        )

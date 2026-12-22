from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User
from posts.models import Post
from social.models import Like , Follow


class LikeTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='liker',
            password='StrongTestPass123!'
        )
        self.author = User.objects.create_user(
            username='author',
            password='StrongTestPass123!'
        )
        self.post = Post.objects.create(
            author=self.author,
            content='A post to test likes.'
        )

    def test_user_can_like_post(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('toggle_like', args=[self.post.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Like.objects.filter(
                user=self.user,
                post=self.post
            ).exists()
        )

    def test_user_can_unlike_post(self):
        self.client.force_login(self.user)

        Like.objects.create(
            user=self.user,
            post=self.post
        )

        response = self.client.post(
            reverse('toggle_like', args=[self.post.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Like.objects.filter(
                user=self.user,
                post=self.post
            ).exists()
        )

    def test_unauthenticated_user_cannot_like(self):
        response = self.client.post(
            reverse('toggle_like', args=[self.post.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Like.objects.count(), 0)


class FollowTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='follower',
            password='StrongTestPass123!'
        )
        self.target = User.objects.create_user(
            username='target',
            password='StrongTestPass123!'
        )

        # The profile is needed for the profile redirect.
        from accounts.models import Profile
        Profile.objects.create(user=self.target)

    def test_user_can_follow_another_user(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('toggle_follow', args=[self.target.username])
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Follow.objects.filter(
                follower=self.user,
                following=self.target
            ).exists()
        )

    def test_user_can_unfollow_another_user(self):
        self.client.force_login(self.user)

        Follow.objects.create(
            follower=self.user,
            following=self.target
        )

        response = self.client.post(
            reverse('toggle_follow', args=[self.target.username])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Follow.objects.filter(
                follower=self.user,
                following=self.target
            ).exists()
        )

    def test_user_cannot_follow_themselves(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('toggle_follow', args=[self.user.username])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Follow.objects.filter(
                follower=self.user,
                following=self.user
            ).exists()
        )

    def test_unauthenticated_user_cannot_follow(self):
        response = self.client.post(
            reverse('toggle_follow', args=[self.target.username])
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Follow.objects.count(), 0)

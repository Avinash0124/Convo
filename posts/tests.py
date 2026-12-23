from django.test import TestCase
from django.urls import reverse
from django.contrib.auth.models import User

from posts.models import Post , Comment


class PostCreationTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            password='StrongTestPass123!'
        )

    def test_authenticated_user_can_create_post(self):
        self.client.login(
            username='testuser',
            password='StrongTestPass123!'
        )

        response = self.client.post(
            reverse('create_post'),
            {
                'content': 'This is my first test post.'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Post.objects.count(), 1)

        post = Post.objects.first()

        self.assertEqual(post.content, 'This is my first test post.')
        self.assertEqual(post.author, self.user)

    def test_unauthenticated_user_cannot_create_post(self):
        response = self.client.post(
            reverse('create_post'),
            {
                'content': 'Unauthorized post.'
            }
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Post.objects.count(), 0)


class PostDeletionTests(TestCase):
    def setUp(self):
        self.owner = User.objects.create_user(
            username='owner',
            password='StrongTestPass123!'
        )
        self.other_user = User.objects.create_user(
            username='otheruser',
            password='StrongTestPass123!'
        )
        self.post = Post.objects.create(
            author=self.owner,
            content='Post to test deletion.'
        )

    def test_owner_can_delete_post(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse('delete_post', args=[self.post.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Post.objects.filter(id=self.post.id).exists()
        )

    def test_other_user_cannot_delete_post(self):
        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse('delete_post', args=[self.post.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertTrue(
            Post.objects.filter(id=self.post.id).exists()
        )

    def test_get_request_cannot_delete_post(self):
        self.client.force_login(self.owner)

        response = self.client.get(
            reverse('delete_post', args=[self.post.id])
        )

        self.assertEqual(response.status_code, 405)
        self.assertTrue(
            Post.objects.filter(id=self.post.id).exists()
        )


class CommentCreationTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='commenter',
            password='StrongTestPass123!'
        )
        self.post_owner = User.objects.create_user(
            username='postowner',
            password='StrongTestPass123!'
        )
        self.post = Post.objects.create(
            author=self.post_owner,
            content='A post to receive comments.'
        )

    def test_authenticated_user_can_comment(self):
        self.client.force_login(self.user)

        response = self.client.post(
            reverse('create_comment', args=[self.post.id]),
            {'content': 'This is a test comment.'}
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Comment.objects.count(), 1)

        comment = Comment.objects.first()
        self.assertEqual(comment.content, 'This is a test comment.')
        self.assertEqual(comment.author, self.user)
        self.assertEqual(comment.post, self.post)

    def test_unauthenticated_user_cannot_comment(self):
        response = self.client.post(
            reverse('create_comment', args=[self.post.id]),
            {'content': 'Unauthorized comment.'}
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Comment.objects.count(), 0)


class FeedTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='feeduser',
            password='StrongTestPass123!'
        )

        self.post = Post.objects.create(
            author=self.user,
            content='Welcome to the Convo feed!'
        )

    def test_feed_is_accessible(self):
        response = self.client.get(
            reverse('feed')
        )

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response,
            'Welcome to the Convo feed!'
        )

    def test_feed_displays_post_author(self):
        response = self.client.get(
            reverse('feed')
        )

        self.assertContains(response, 'feeduser')

class CommentDeletionTests(TestCase):

    def setUp(self):
        self.owner = User.objects.create_user(
            username='commentowner',
            password='StrongTestPass123!'
        )

        self.other_user = User.objects.create_user(
            username='otheruser',
            password='StrongTestPass123!'
        )

        self.post = Post.objects.create(
            author=self.other_user,
            content='Post for comment deletion testing.'
        )

        self.comment = Comment.objects.create(
            post=self.post,
            author=self.owner,
            content='Comment to test deletion.'
        )

    def test_owner_can_delete_comment(self):
        self.client.force_login(self.owner)

        response = self.client.post(
            reverse(
                'delete_comment',
                args=[self.comment.id]
            )
        )

        self.assertEqual(response.status_code, 302)

        self.assertFalse(
            Comment.objects.filter(
                id=self.comment.id
            ).exists()
        )

    def test_other_user_cannot_delete_comment(self):
        self.client.force_login(self.other_user)

        response = self.client.post(
            reverse(
                'delete_comment',
                args=[self.comment.id]
            )
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            Comment.objects.filter(
                id=self.comment.id
            ).exists()
        )

    def test_get_request_cannot_delete_comment(self):
        self.client.force_login(self.owner)

        response = self.client.get(
            reverse(
                'delete_comment',
                args=[self.comment.id]
            )
        )

        self.assertEqual(response.status_code, 405)

        self.assertTrue(
            Comment.objects.filter(
                id=self.comment.id
            ).exists()
        )

    def test_unauthenticated_user_cannot_delete_comment(self):
        response = self.client.post(
            reverse(
                'delete_comment',
                args=[self.comment.id]
            )
        )

        self.assertEqual(response.status_code, 302)

        self.assertTrue(
            Comment.objects.filter(
                id=self.comment.id
            ).exists()
        )
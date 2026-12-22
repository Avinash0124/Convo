from django.db import models
from django.conf import settings
from posts.models import Post

class Like(models.Model):

    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                             on_delete=models.CASCADE,
                             related_name='likes'
                             )

    post = models.ForeignKey(Post,
                             on_delete=models.CASCADE,
                             related_name='likes'
                             )

    created_at = models.DateTimeField(auto_now_add=True)

class Meta:
    constraints = [
        models.UniqueConstraint(fields=['user', 'post'],
                                name='unique_user_post_like')
    ]

def __str__(self):
    return f"{self.user.username} likes {self.post.id}"

class Follow(models.Model):

    follower = models.ForeignKey(settings.AUTH_USER_MODEL,
                                 on_delete=models.CASCADE,
                                 related_name='following_relationships'
                                 )

    following = models.ForeignKey(settings.AUTH_USER_MODEL,
                                  on_delete=models.CASCADE,
                                  related_name='follower_relationships'
                                  )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=['follower', 'following'],
                                    name='unique_user_follow'),
                                    models.CheckConstraint(
                                        condition=~models.Q(
                                            follower=models.F('following')
                                        ),
                                        name='prevent_self_follow'
                                    )]
    

    def __str__(self):
        return f"{self.follower.username} follows {self.following.username}"
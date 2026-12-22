from django.urls import path
from .views import (create_post_view,
                    feed_view,
                    delete_post_view,
                    create_comment_view,)

urlpatterns=[
    path('', feed_view, name='feed'),
    path('create/', create_post_view, name='create_post'),
    path('delete/<int:post_id>/', delete_post_view, name='delete_post'),
    path(
        'comment/<int:post_id>/',
        create_comment_view,
        name='create_comment'
    ),
]
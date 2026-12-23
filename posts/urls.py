from django.urls import path
from .views import (create_post_view,
                    feed_view,
                    delete_post_view,
                    create_comment_view,
                    delete_comment_view,
                    edit_post_view)

urlpatterns=[
    path('', feed_view, name='feed'),
    path('create/', create_post_view, name='create_post'),
    path('edit/<int:post_id>/', edit_post_view, name='edit_post'),
    path('delete/<int:post_id>/', delete_post_view, name='delete_post'),
    path(
        'comment/<int:post_id>/',
        create_comment_view,
        name='create_comment'
    ),
    path(
        'comment/delete/<int:comment_id>/',
        delete_comment_view,
        name='delete_comment'
    ),
]
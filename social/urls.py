from django.urls import path

from .views import (
    toggle_like_view,
    toggle_follow_view,
)

urlpatterns = [
    path(
        'like/<int:post_id>/',
        toggle_like_view,
        name='toggle_like'
    ),
    path(
        'follow/<str:username>/',
        toggle_follow_view,
        name='toggle_follow'
    ),
]
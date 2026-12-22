from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from posts.models import Post
from .models import Follow, Like
from django.contrib import messages
from django.contrib.auth.models import User

@login_required
@require_POST
def toggle_like_view(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like = Like.objects.filter(
        user=request.user,
        post=post
    )

    if like.exists():
        like.delete()
    else:
        Like.objects.create(
            user=request.user,
            post=post
        )
    return redirect('feed')


@login_required
@require_POST
def toggle_follow_view(request, username):
    target_user = get_object_or_404(
        User,
        username=username
    )

    if target_user == request.user:
        messages.error(
            request,
            'You cannot follow yourself.'
        )
        return redirect(
            'profile',
            username=username
        )

    follow = Follow.objects.filter(
        follower=request.user,
        following=target_user
    )

    if follow.exists():
        follow.delete()
        messages.success(
            request,
            f'You unfollowed {username}.'
        )
    else:
        Follow.objects.create(
            follower=request.user,
            following=target_user
        )
        messages.success(
            request,
            f'You are now following {username}.'
        )

    return redirect(
        'profile',
        username=username
    )

    
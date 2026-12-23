from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PostForm , CommentForm
from .models import Post , Comment
from django.views.decorators.http import require_POST
from django.db.models import Exists, OuterRef
from social.models import Like
from django.core.paginator import Paginator

@login_required
def create_post_view(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        
        if form.is_valid():
            post = form.save(commit=False)
            
            post.author = request.user
            post.save()
            
            messages.success(request, 
                             'Post created successfully!'
                             )
            return redirect('feed')
    else:
        form = PostForm()
    
    return render(request, 
                  'posts/create_post.html', 
                  {'form': form}
                )

@login_required
def edit_post_view(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id
    )

    if post.author != request.user:
        messages.error(
            request,
            'You are not authorized to edit this post.'
        )
        return redirect('feed')

    if request.method == 'POST':
        form = PostForm(
            request.POST,
            instance=post
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Post updated successfully!'
            )

            return redirect('feed')

    else:
        form = PostForm(instance=post)

    return render(
        request,
        'posts/edit_post.html',
        {'form': form, 'post': post}
    )

def feed_view(request):
    posts = Post.objects.select_related(
        'author'
    ).prefetch_related(
        'likes',
        'comments__author'
    ).order_by('-created_at')

    if request.user.is_authenticated:
        user_likes = Like.objects.filter(
            post=OuterRef('pk'),
            user=request.user
        )

        posts = posts.annotate(
            liked_by_user=Exists(user_likes)
        )
    else:
        posts = posts.annotate(
            liked_by_user=Exists(
                Like.objects.none()
            )
        )

    paginator = Paginator(posts, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(
        request,
        'posts/feed.html',
        {
            'posts': page_obj,
            'page_obj': page_obj,
        }
    )


@login_required
@require_POST
def delete_post_view(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id
    )

    if post.author != request.user:
        messages.error(
            request,
            'You are not authorized to delete this post.'
        )
        return redirect('feed')
    post.delete()

    messages.success(
        request,
        'Post deleted successfully!'
    )
    return redirect('feed')

@login_required
@require_POST
def create_comment_view(request, post_id):
    post = get_object_or_404(
        Post,
        id=post_id
    )

    form = CommentForm(request.POST)
    
    if form.is_valid():
        comment = form.save(commit=False)
        comment.post = post
        comment.author = request.user
        comment.save()

        messages.success(
            request,
            'Comment added successfully!'
        )
    else:
        messages.error(
            request,
            'There was an error adding your comment.'
        )
    
    return redirect('feed')

@login_required
@require_POST
def delete_comment_view(request, comment_id):
    comment = get_object_or_404(
        Comment,
        id=comment_id
    )

    if comment.author != request.user:
        messages.error(
            request,
            'You are not authorized to delete this comment.'
        )
        return redirect('feed')

    comment.delete()

    messages.success(
        request,
        'Comment deleted successfully!'
    )

    return redirect('feed')
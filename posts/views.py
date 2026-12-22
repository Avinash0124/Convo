from django.shortcuts import render , redirect , get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PostForm , CommentForm
from .models import Post , Comment
from django.views.decorators.http import require_POST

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

def feed_view(request):
    posts = Post.objects.select_related(
        'author'
    ).prefetch_related(
        'likes',
        'comments'
    ).order_by('-created_at')

    return render(
        request,
        'posts/feed.html',
        {'posts': posts}    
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
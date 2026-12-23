from django.shortcuts import render,redirect
from django.contrib import messages

from posts.models import Post
from .forms import RegisterForm
from django.contrib.auth.views import LoginView,LogoutView
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from .models import Profile
from .forms import ProfileForm
from social.models import Follow


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your account has been created successfully. You can now log in.'
            )
            return redirect('login')
    else:
        form = RegisterForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'

class CustomLogoutView(LogoutView):
    next_page = 'login'


def profile_view(request, username):
    profile = get_object_or_404(
        Profile,
        user__username=username
    )

    is_following = False

    if request.user.is_authenticated:
        is_following = Follow.objects.filter(
            follower=request.user,
            following=profile.user
        ).exists()

    posts = Post.objects.filter(
        author=profile.user
    ).order_by('-created_at')

    followers_count = Follow.objects.filter(
        following=profile.user
    ).count()

    following_count = Follow.objects.filter(
        follower=profile.user
    ).count()

    return render(
        request,
        'accounts/profile.html',
        {
            'profile': profile,
            'is_following': is_following,
            'posts': posts,
            'followers_count': followers_count,
            'following_count': following_count,
        }
    )


@login_required
def edit_profile_view(request):
    profile, created = Profile.objects.get_or_create(
    user=request.user
)

    if request.method == 'POST':
        form=ProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Your profile has been updated successfully.'
            )
            return redirect(
                'profile',
                username=request.user.username
            )
    else:
        form=ProfileForm(instance=profile)

    return render(
        request,
        'accounts/edit_profile.html',
        {'form': form}
    )

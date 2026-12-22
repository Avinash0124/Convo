from django.urls import path
from .views import (register_view, 
                    CustomLoginView, 
                    CustomLogoutView,
                    profile_view,
                    edit_profile_view,
)

urlpatterns=[
    path('register/', register_view, name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', CustomLogoutView.as_view(), name='logout'),
    path('profile/edit/', edit_profile_view, name='edit_profile'),
    path('profile/<str:username>/', profile_view, name='profile'),
]

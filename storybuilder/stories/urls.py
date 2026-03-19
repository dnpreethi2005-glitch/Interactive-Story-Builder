"""
URL patterns for the stories app.
"""
from django.urls import path
from .views import (
    home_view,
    register_view,
    login_view,
    logout_view,
    create_story_view,
    story_detail_view,
    add_continuation_view,
    vote_view,
    add_comment_view,
    trending_view,
    search_view,
    user_profile_view,
    my_dashboard_view,
    story_branch_api,
)

urlpatterns = [
    # Home & Auth
    path('', home_view, name='home'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    # Stories
    path('create-story/', create_story_view, name='create_story'),
    path('story/<int:pk>/', story_detail_view, name='story_detail'),
    path('story/<int:pk>/continue/', add_continuation_view, name='add_continuation'),

    # Voting & Comments
    path('api/vote/<int:part_id>/', vote_view, name='vote'),
    path('story-part/<int:part_id>/comment/', add_comment_view, name='add_comment'),

    # Discovery
    path('trending/', trending_view, name='trending'),
    path('search/', search_view, name='search'),

    # User Profile
    path('profile/<str:username>/', user_profile_view, name='user_profile'),
    path('dashboard/', my_dashboard_view, name='dashboard'),

    # APIs
    path('api/story-branch/<int:part_id>/', story_branch_api, name='story_branch_api'),
]

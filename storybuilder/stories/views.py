"""
Views for the Story Builder application.
Handles all HTTP requests and business logic.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Q, Count, Sum, F
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from django.utils import timezone
from datetime import timedelta
from .models import Story, StoryPart, Vote, Comment
from .forms import (
    UserRegistrationForm,
    StoryForm,
    StoryPartForm,
    CommentForm,
    SearchForm
)


# ==================== AUTHENTICATION VIEWS ====================

def register_view(request):
    """Handle user registration."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserRegistrationForm()

    return render(request, 'register.html', {'form': form})


def login_view(request):
    """Handle user login."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})

    return render(request, 'login.html')


@login_required(login_url='login')
def logout_view(request):
    """Handle user logout."""
    logout(request)
    return redirect('home')


# ==================== STORY VIEWS ====================

def home_view(request):
    """Display home page with featured and trending stories."""
    # Get trending stories from last 7 days
    seven_days_ago = timezone.now() - timedelta(days=7)
    
    trending_stories = Story.objects.filter(
        is_active=True,
        parts__votes__created_date__gte=seven_days_ago
    ).annotate(
        recent_votes=Count('parts__votes')
    ).order_by('-recent_votes')[:6]

    # Get recent stories
    recent_stories = Story.objects.filter(is_active=True).order_by('-created_date')[:6]

    # Get most continued stories
    most_continued = Story.objects.annotate(
        continuation_count=Count('parts', filter=Q(parts__parent_part__isnull=False))
    ).filter(is_active=True).order_by('-continuation_count')[:6]

    context = {
        'trending_stories': trending_stories,
        'recent_stories': recent_stories,
        'most_continued': most_continued,
    }
    return render(request, 'home.html', context)


@login_required(login_url='login')
def create_story_view(request):
    """Allow user to create a new story."""
    if request.method == 'POST':
        form = StoryForm(request.POST)
        if form.is_valid():
            story = form.save(commit=False)
            story.created_by = request.user
            story.save()

            # Create initial story part from description
            StoryPart.objects.create(
                story=story,
                content=form.cleaned_data['description'],
                author=request.user,
            )
            return redirect('story_detail', pk=story.id)
    else:
        form = StoryForm()

    return render(request, 'create_story.html', {'form': form})


def story_detail_view(request, pk):
    """Display story with all its branches."""
    story = get_object_or_404(Story, pk=pk, is_active=True)
    
    # Increment view count
    story.view_count += 1
    story.save(update_fields=['view_count'])

    # Get initial part
    initial_part = story.get_initial_part()
    
    # Get direct continuations of initial part (immediate branches)
    continuations = initial_part.continuations.all().order_by('-total_votes')

    # Check user vote on initial part
    user_vote = None
    if request.user.is_authenticated:
        user_vote = initial_part.votes.filter(user=request.user).first()

    context = {
        'story': story,
        'initial_part': initial_part,
        'continuations': continuations,
        'user_vote': user_vote,
    }
    return render(request, 'story_detail.html', context)


@login_required(login_url='login')
def add_continuation_view(request, pk):
    """Allow user to add a continuation to a story."""
    story_part = get_object_or_404(StoryPart, pk=pk)
    story = story_part.story

    if request.method == 'POST':
        form = StoryPartForm(request.POST)
        if form.is_valid():
            continuation = form.save(commit=False)
            continuation.story = story
            continuation.parent_part = story_part
            continuation.author = request.user
            continuation.save()
            return redirect('story_detail', pk=story.id)
    else:
        form = StoryPartForm()

    context = {
        'story': story,
        'story_part': story_part,
        'form': form,
    }
    return render(request, 'add_continuation.html', context)


# ==================== VOTING VIEWS ====================

@login_required(login_url='login')
@require_http_methods(["POST"])
def vote_view(request, part_id):
    """Handle voting on story parts."""
    story_part = get_object_or_404(StoryPart, pk=part_id)
    vote_type = request.POST.get('vote_type', 'like')

    # Check if vote_type is valid
    if vote_type not in ['like', 'dislike']:
        return JsonResponse({'error': 'Invalid vote type'}, status=400)

    # Check if user already voted on this part
    existing_vote = Vote.objects.filter(user=request.user, story_part=story_part).first()
    response_vote_type = vote_type
    
    if existing_vote:
        # Change vote if different, remove if same
        if existing_vote.vote_type == vote_type:
            existing_vote.delete()
            story_part.total_votes = max(0, story_part.total_votes - 1)
            response_vote_type = 'deleted'
        else:
            # Change vote type
            existing_vote.vote_type = vote_type
            existing_vote.save()
            response_vote_type = vote_type
    else:
        # Create new vote
        Vote.objects.create(
            user=request.user,
            story_part=story_part,
            vote_type=vote_type
        )
        story_part.total_votes += 1
        response_vote_type = vote_type

    story_part.save(update_fields=['total_votes'])
    story_part.story.total_votes = story_part.story.parts.aggregate(Sum('total_votes'))['total_votes__sum'] or 0
    story_part.story.save(update_fields=['total_votes'])

    return JsonResponse({
        'success': True,
        'votes': story_part.total_votes,
        'vote_type': response_vote_type
    })


# ==================== COMMENT VIEWS ====================

@login_required(login_url='login')
def add_comment_view(request, part_id):
    """Add a comment to a story part."""
    story_part = get_object_or_404(StoryPart, pk=part_id)

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.story_part = story_part
            comment.user = request.user
            comment.save()

    return redirect('story_detail', pk=story_part.story.id)


# ==================== TRENDING & DISCOVERY VIEWS ====================

def trending_view(request):
    """Display trending stories based on recent votes."""
    form = SearchForm(request.GET)

    # Get trending stories from last 7 days
    seven_days_ago = timezone.now() - timedelta(days=7)
    
    stories = Story.objects.filter(is_active=True).annotate(
        recent_votes=Count('parts__votes', filter=Q(parts__votes__created_date__gte=seven_days_ago)),
        total_continues=Count('parts', filter=Q(parts__parent_part__isnull=False))
    ).order_by('-recent_votes')

    # Apply category filter
    if form.is_valid() and form.cleaned_data.get('category'):
        stories = stories.filter(category=form.cleaned_data['category'])

    # Apply search query
    if form.is_valid() and form.cleaned_data.get('query'):
        query = form.cleaned_data['query']
        stories = stories.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(created_by__username__icontains=query)
        )

    # Apply sorting
    if form.is_valid() and form.cleaned_data.get('sort_by'):
        sort_by = form.cleaned_data['sort_by']
        if sort_by == 'recent':
            stories = stories.order_by('-created_date')
        elif sort_by == 'popular':
            stories = stories.order_by('-total_continues')

    context = {
        'stories': stories[:50],
        'form': form,
    }
    return render(request, 'trending.html', context)


# ==================== USER PROFILE VIEWS ====================

def user_profile_view(request, username):
    """Display user profile with their stories."""
    user = get_object_or_404(User, username=username)
    
    # Get user's created stories
    created_stories = user.created_stories.filter(is_active=True)
    
    # Get statistics
    total_votes_received = Sum('parts__total_votes')
    story_stats = {
        'created_stories': created_stories.count(),
        'total_continuations': StoryPart.objects.filter(
            author=user,
            parent_part__isnull=False
        ).count(),
        'total_comments': Comment.objects.filter(user=user).count(),
        'total_votes_submitted': Vote.objects.filter(user=user).count(),
    }

    context = {
        'profile_user': user,
        'created_stories': created_stories.order_by('-created_date')[:10],
        'story_stats': story_stats,
    }
    return render(request, 'profile.html', context)


@login_required(login_url='login')
def my_dashboard_view(request):
    """Display user's personal dashboard."""
    user = request.user
    
    # Get user's stories
    my_stories = user.created_stories.filter(is_active=True)
    
    # Calculate statistics
    total_views = sum([s.view_count for s in my_stories])
    total_continuations = StoryPart.objects.filter(
        story__created_by=user
    ).exclude(parent_part__isnull=True).count()
    
    total_votes = StoryPart.objects.filter(
        story__created_by=user
    ).aggregate(Sum('total_votes'))['total_votes__sum'] or 0

    context = {
        'my_stories': my_stories.order_by('-created_date'),
        'total_views': total_views,
        'total_continuations': total_continuations,
        'total_votes': total_votes,
    }
    return render(request, 'dashboard.html', context)


# ==================== SEARCH & FILTER VIEW ====================

def search_view(request):
    """Search and filter stories."""
    form = SearchForm(request.GET)
    stories = Story.objects.filter(is_active=True)

    if form.is_valid():
        # Apply search query
        if form.cleaned_data.get('query'):
            query = form.cleaned_data['query']
            stories = stories.filter(
                Q(title__icontains=query) |
                Q(description__icontains=query) |
                Q(created_by__username__icontains=query)
            )

        # Apply category filter
        if form.cleaned_data.get('category'):
            stories = stories.filter(category=form.cleaned_data['category'])

        # Apply sorting
        if form.cleaned_data.get('sort_by') == 'recent':
            stories = stories.order_by('-created_date')
        elif form.cleaned_data.get('sort_by') == 'popular':
            stories = stories.annotate(
                continuation_count=Count('parts', filter=Q(parts__parent_part__isnull=False))
            ).order_by('-continuation_count')
        else:  # trending
            stories = stories.order_by('-total_votes')

    context = {
        'stories': stories[:50],
        'form': form,
        'total_results': stories.count(),
    }
    return render(request, 'search.html', context)


# ==================== API ENDPOINTS ====================

def story_branch_api(request, part_id):
    """API endpoint to get story branch data for visualization."""
    part = get_object_or_404(StoryPart, pk=part_id)
    
    def get_tree(story_part):
        """Recursively build story tree."""
        continuations = story_part.continuations.all().order_by('-total_votes')
        tree = {
            'id': story_part.id,
            'author': story_part.author.username,
            'votes': story_part.total_votes,
            'content_preview': story_part.content[:100] + '...',
            'word_count': story_part.word_count,
            'children': [get_tree(cont) for cont in continuations],
        }
        return tree

    tree_data = get_tree(part)
    return JsonResponse(tree_data)

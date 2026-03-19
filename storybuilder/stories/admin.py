"""
Django admin configuration for Story Builder.
"""
from django.contrib import admin
from .models import Story, StoryPart, Vote, Comment


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
    """Admin configuration for Story model."""
    list_display = ('title', 'category', 'created_by', 'created_date', 'total_votes', 'view_count', 'is_active')
    list_filter = ('category', 'is_active', 'created_date')
    search_fields = ('title', 'description', 'created_by__username')
    readonly_fields = ('created_date', 'updated_date', 'total_votes', 'view_count')
    date_hierarchy = 'created_date'
    ordering = ('-created_date',)


@admin.register(StoryPart)
class StoryPartAdmin(admin.ModelAdmin):
    """Admin configuration for StoryPart model."""
    list_display = ('story', 'author', 'created_date', 'total_votes', 'word_count', 'is_featured')
    list_filter = ('is_featured', 'created_date', 'story')
    search_fields = ('content', 'author__username', 'story__title')
    readonly_fields = ('created_date', 'total_votes', 'word_count')
    date_hierarchy = 'created_date'
    ordering = ('-created_date',)


@admin.register(Vote)
class VoteAdmin(admin.ModelAdmin):
    """Admin configuration for Vote model."""
    list_display = ('user', 'story_part', 'vote_type', 'created_date')
    list_filter = ('vote_type', 'created_date')
    search_fields = ('user__username', 'story_part__story__title')
    readonly_fields = ('created_date',)
    date_hierarchy = 'created_date'


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    """Admin configuration for Comment model."""
    list_display = ('user', 'story_part', 'created_date', 'updated_date')
    list_filter = ('created_date',)
    search_fields = ('user__username', 'content', 'story_part__story__title')
    readonly_fields = ('created_date', 'updated_date')
    date_hierarchy = 'created_date'

"""
Database models for the Story Builder application.
"""
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone


class Story(models.Model):
    """
    Represents a story that can be continued by multiple users.
    """
    CATEGORY_CHOICES = [
        ('fantasy', 'Fantasy'),
        ('scifi', 'Science Fiction'),
        ('romance', 'Romance'),
        ('mystery', 'Mystery'),
        ('thriller', 'Thriller'),
        ('horror', 'Horror'),
        ('comedy', 'Comedy'),
        ('drama', 'Drama'),
        ('adventure', 'Adventure'),
        ('other', 'Other'),
    ]

    id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=300, unique=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='fantasy')
    description = models.TextField(max_length=1000, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='created_stories')
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    total_votes = models.IntegerField(default=0)
    view_count = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_date']
        indexes = [
            models.Index(fields=['-total_votes']),
            models.Index(fields=['-created_date']),
        ]

    def __str__(self):
        return f"{self.title} by {self.created_by.username}"

    def get_initial_part(self):
        """Get the initial/root story part."""
        return self.parts.filter(parent_part__isnull=True).first()

    def get_continuation_count(self):
        """Count total number of continuations."""
        return self.parts.exclude(parent_part__isnull=True).count()


class StoryPart(models.Model):
    """
    Represents a part of a story - either initial content or a continuation.
    Multiple parts can branch from a single parent (creating story branches).
    """
    id = models.AutoField(primary_key=True)
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='parts')
    parent_part = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='continuations'
    )
    content = models.TextField()
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='story_parts')
    created_date = models.DateTimeField(auto_now_add=True)
    total_votes = models.IntegerField(default=0)
    is_featured = models.BooleanField(default=False)  # Canonical/main branch
    word_count = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-total_votes', '-created_date']
        indexes = [
            models.Index(fields=['story', '-total_votes']),
            models.Index(fields=['parent_part', '-total_votes']),
        ]

    def __str__(self):
        return f"Part of {self.story.title} by {self.author.username}"

    def save(self, *args, **kwargs):
        """Override save to calculate word count."""
        self.word_count = len(self.content.split())
        super().save(*args, **kwargs)

    def get_continuation_branches(self):
        """Get all direct continuations of this part."""
        return self.continuations.all()

    def get_depth(self):
        """Calculate depth in story tree (0 for root)."""
        if self.parent_part is None:
            return 0
        depth = 1
        current = self.parent_part
        while current.parent_part is not None:
            depth += 1
            current = current.parent_part
        return depth


class Vote(models.Model):
    """
    Represents a vote (like/dislike) on a story part by a user.
    """
    VOTE_CHOICES = [
        ('like', 'Like'),
        ('dislike', 'Dislike'),
    ]

    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='votes')
    story_part = models.ForeignKey(StoryPart, on_delete=models.CASCADE, related_name='votes')
    vote_type = models.CharField(max_length=10, choices=VOTE_CHOICES)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'story_part')
        indexes = [
            models.Index(fields=['story_part', 'vote_type']),
        ]

    def __str__(self):
        return f"{self.user.username} - {self.vote_type} on {self.story_part.story.title}"


class Comment(models.Model):
    """
    Represents a comment on a story part.
    """
    id = models.AutoField(primary_key=True)
    story_part = models.ForeignKey(StoryPart, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField(max_length=2000)
    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_date']
        indexes = [
            models.Index(fields=['story_part', '-created_date']),
        ]

    def __str__(self):
        return f"Comment by {self.user.username} on {self.story_part.story.title}"

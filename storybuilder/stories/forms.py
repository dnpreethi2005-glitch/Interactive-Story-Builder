"""
Forms for the Story Builder application.
"""
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Story, StoryPart, Comment


class UserRegistrationForm(UserCreationForm):
    """Form for user registration."""
    email = forms.EmailField(required=True)
    username = forms.CharField(max_length=150, required=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already registered.")
        return email


class StoryForm(forms.ModelForm):
    """Form for creating a new story."""
    class Meta:
        model = Story
        fields = ('title', 'category', 'description')
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter story title',
                'maxlength': '300'
            }),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Enter initial story content (200-2000 words)',
                'rows': 10,
                'maxlength': '5000'
            }),
        }


class StoryPartForm(forms.ModelForm):
    """Form for adding a continuation to a story."""
    class Meta:
        model = StoryPart
        fields = ('content',)
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Continue the story... (200-2000 words)',
                'rows': 8,
                'minlength': '200',
            }),
        }


class CommentForm(forms.ModelForm):
    """Form for adding a comment to a story part."""
    class Meta:
        model = Comment
        fields = ('content',)
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write your comment here...',
                'rows': 3,
                'maxlength': '2000'
            }),
        }


class SearchForm(forms.Form):
    """Form for searching stories."""
    query = forms.CharField(
        max_length=200,
        required=False,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search stories by title or author...'
        })
    )
    category = forms.ChoiceField(
        required=False,
        choices=[('', 'All Categories')] + Story.CATEGORY_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    sort_by = forms.ChoiceField(
        required=False,
        choices=[
            ('trending', 'Trending (Most Voted)'),
            ('recent', 'Recent'),
            ('popular', 'Most Continued'),
        ],
        widget=forms.Select(attrs={'class': 'form-control'})
    )

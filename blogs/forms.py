from django import forms

from .models import BlogPost


class NewPostForm(forms.ModelForm):
    """Form used only when creating a new post."""

    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Post title'}),
            'text': forms.Textarea(attrs={'rows': 8, 'placeholder': 'Write your post here...'}),
        }


class EditPostForm(forms.ModelForm):
    """Form used only when editing an existing post."""

    class Meta:
        model = BlogPost
        fields = ['title', 'text']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Post title'}),
            'text': forms.Textarea(attrs={'rows': 8, 'placeholder': 'Write your post here...'}),
        }

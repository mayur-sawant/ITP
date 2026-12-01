from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'slug', 'excerpt', 'content', 'image', 'author', 'featured')
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'A title worth opening'}),
            'slug': forms.TextInput(attrs={'placeholder': 'your-post-slug'}),
            'excerpt': forms.Textarea(attrs={'rows': 3, 'placeholder': 'A short introduction for the home page'}),
            'content': forms.Textarea(attrs={'rows': 12, 'placeholder': 'Write the story...'}),
            'image': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
            'author': forms.TextInput(attrs={'placeholder': 'Your name'}),
        }
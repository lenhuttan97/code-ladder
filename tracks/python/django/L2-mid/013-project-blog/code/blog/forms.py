from django import forms

from blog.models import Comment, Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["title", "body", "published_at"]


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["text"]

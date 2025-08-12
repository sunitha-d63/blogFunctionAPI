from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import BlogPost, Comment

class CommentSerializer(serializers.ModelSerializer):
    comment_text = serializers.CharField(required=True, allow_blank=False)

    class Meta:
        model = Comment
        fields = ['id', 'post', 'commenter_name', 'comment_text', 'created_at']
        read_only_fields = ['id', 'created_at']


class BlogPostSerializer(serializers.ModelSerializer):
    title = serializers.CharField(
        max_length=200,
        validators=[UniqueValidator(queryset=BlogPost.objects.all(), message="Title must be unique.")]
    )
    comments = CommentSerializer(many=True, read_only=True)  

    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'content', 'author', 'published_date', 'comments']
        read_only_fields = ['id', 'published_date']

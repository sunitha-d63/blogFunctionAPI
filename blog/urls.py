from django.urls import path
from .views import BlogPostListCreateAPIView, BlogPostDetailAPIView, post_comments

urlpatterns = [
    path('posts/', BlogPostListCreateAPIView.as_view(), name='post-list-create'),
    path('posts/<int:pk>/', BlogPostDetailAPIView.as_view(), name='post-detail'),
    path('posts/<int:post_pk>/comments/', post_comments, name='post-comments'),
]

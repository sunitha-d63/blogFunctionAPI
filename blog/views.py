from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import BlogPost, Comment
from .serializers import BlogPostSerializer, CommentSerializer

class BlogPostListCreateAPIView(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer


class BlogPostDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

@api_view(['GET'])
def post_comments(request, post_pk):
    try:
        post = BlogPost.objects.get(pk=post_pk)
    except BlogPost.DoesNotExist:
        return Response({'detail': 'Post not found.'}, status=status.HTTP_404_NOT_FOUND)

    comments = post.comments.all()  
    serializer = CommentSerializer(comments, many=True)
    return Response(serializer.data)

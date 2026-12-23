from drf_spectacular.utils import extend_schema
from rest_framework import permissions, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .models import Post, Tag
from .permissions import IsAuthorOrReadOnly
from .serializers import MeSerializer, PostSerializer, TagSerializer


class PostViewSet(viewsets.ModelViewSet):
    """list, create, retrieve, update, partial_update, destroy"""
    serializer_class = PostSerializer
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly,  # writing needs login
        IsAuthorOrReadOnly,                     # changing needs author
    ]

    def get_queryset(self):
        posts = Post.objects.select_related("author")
        posts = posts.prefetch_related("tags")
        author = self.request.query_params.get("author")
        if author:  # e.g. /api/v1/posts/?author=aline
            posts = posts.filter(author__username=author)
        return posts

    def perform_create(self, serializer):
        # the author is whoever owns the token, never the request body
        serializer.save(author=self.request.user)


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

    def get_permissions(self):
        if self.action in ["list", "retrieve"]:
            return [permissions.AllowAny()]   # anyone may read tags
        return [permissions.IsAdminUser()]    # only staff manage them


@extend_schema(responses=MeSerializer)  # tells the docs what comes back
@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def me(request, version):
    """The logged-in user's own account and profile."""
    serializer = MeSerializer(request.user)
    return Response(serializer.data)
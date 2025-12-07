from rest_framework import viewsets

from .models import post

from .Serializers import postSerializer


class PostViewset(viewsets.ModelViewSet):
    queryset=post.objects.all()
    serializer_class=postSerializer













from django.http import JsonResponse
from rest_framework import status
from rest_framework.generics import ListAPIView, CreateAPIView, ListCreateAPIView, RetrieveAPIView, UpdateAPIView, \
    RetrieveUpdateAPIView, RetrieveUpdateDestroyAPIView

from apps.models import Category, Post
from apps.serializers import CategoryModelSerializer, PostModelSerializer


def category_list_api(request):
    categories = Category.objects.all()
    serialized_data = CategoryModelSerializer(categories, many=True).data
    response = {
        'data': serialized_data,
        'code': status.HTTP_200_OK
    }
    return JsonResponse(response)


# class PostListAPIView(ListAPIView):
#     queryset = Post.objects.all()
#     serializer_class = PostModelSerializer
#
#
# class PostCreateAPIView(CreateAPIView):
#     queryset = Post.objects.all()
#     serializer_class = PostModelSerializer


class PostListCreateAPIView(ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostModelSerializer


class PostRetrieveUpdateDestroyAPIView(RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostModelSerializer


"""
# homework

post
todos
albums
photos

{
    "albumId": 1,
    "id": 2,
    "title": "reprehenderit est deserunt velit ipsam",
    "url": "https://via.placeholder.com/600/771796", # URLField
    "thumbnailUrl": "https://via.placeholder.com/150/771796" # Imagefield
  },
"""
from rest_framework.serializers import ModelSerializer

from apps.models import Category, Post


class CategoryModelSerializer(ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']


class PostModelSerializer(ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'

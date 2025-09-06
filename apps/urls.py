from django.urls import path

from apps.views import category_list_api, PostListCreateAPIView, PostRetrieveUpdateDestroyAPIView

urlpatterns = [
    path('categories', category_list_api),
    path('posts', PostListCreateAPIView.as_view()),
    path('posts/<int:pk>', PostRetrieveUpdateDestroyAPIView.as_view()),
]

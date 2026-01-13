from .views import *
from django.urls import path, include

urlpatterns = [
    path('user_list', UserProfileListAPIView.as_view(), name='user-list'),
    path('user_list/<int:pk>/', UserProfileDetailAPIView.as_view(), name='user-list'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='login'),
    path('password_reset/', include('django_rest_passwordreset.urls', namespace='password_reset')),
    path('password_reset/verify_code/', verify_reset_code, name='verify_reset_code'),
    path('stories/create/', StoriesCreateAPIView.as_view(), name='store_create'),

    path('posts/', PostListCreateAPIView.as_view(), name='post-create'),
    path('posts/<int:pk>/', PostRetrieveUpdateDestroyAPIView.as_view(), name='post-detail'),
    path('post-content/<int:pk>/', PostContentUpdateAPIView.as_view(), name='post-content-update'),

    path('posts/like/', PostLikeCreateAPIView.as_view(), name='post-like'),

    path('reviews/', ReviewCreateAPIView.as_view(), name='review-create'),
    path('reviews/<int:pk>/', ReviewDeleteAPIView.as_view(), name='review-delete'),

    path('reviews/like/', ReviewLikeCreateAPIView.as_view(), name='review-like'),

    path('stories/', StoriesListCreateAPIView.as_view(), name='stories-list-create'),
    path('stories/<int:pk>/',StoriesRetrieveUpdateDestroyAPIView.as_view(),name='stories-detail'),

    path('notes/', NotsListCreateAPIView.as_view(), name='notes-list-create'),
    path('notes/<int:pk>/', NotsRetrieveUpdateDestroyAPIView.as_view(),name='notes-detail'),

    path('archive/items/',ArchiveItemListAPIView.as_view(),name='archive-items'),

    path('follow/', FollowingCreateAPIView.as_view(), name='follow-create'),
    path('follow/<int:pk>/', FollowingDeleteAPIView.as_view(), name='follow-delete'),
]

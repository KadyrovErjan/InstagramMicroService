from rest_framework import generics, permissions, status
from .serializers import *
from .models import *
from .permissions import UserCheckPermissions
from rest_framework_simplejwt.tokens import RefreshToken


class RegisterView(generics.CreateAPIView):
    serializer_class = CustomRegisterSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)

class CustomLoginView(generics.GenericAPIView):
    serializer_class = CustomLoginSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(serializer.data, status=status.HTTP_200_OK)

class LogoutView(generics.GenericAPIView):
    serializer_class = LogoutSerializer

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        try:
            refresh_token = serializer.validated_data['refresh']
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response({'detail': 'Невалидный токен'}, status=status.HTTP_400_BAD_REQUEST)


from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import VerifyResetCodeSerializer  # Убедись, что путь правильный

@api_view(['POST'])
def verify_reset_code(request):
    serializer = VerifyResetCodeSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'Пароль успешно сброшен.'}, status=status.HTTP_200_OK)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)



class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializer

class UserProfileDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializer
    permission_classes = [permissions.IsAuthenticated, UserCheckPermissions]

class PostListAPIView(generics.ListAPIView):
    queryset = Post.objects.all()
    serializer_class = PostListSerializer


class PostDetailAPIView(generics.RetrieveAPIView):
    queryset = Post.objects.all()
    serializer_class = PostDetailSerializer


class PostCreateAPIView(generics.CreateAPIView):
    serializer_class = PostCreateSerializer
    permission_classes = [permissions.IsAuthenticated]

class PostLikeAPIView(generics.CreateAPIView):
    serializer_class = PostLikeSerializer
    permission_classes = [permissions.IsAuthenticated]


class ReviewLikeAPIView(generics.CreateAPIView):
    serializer_class = ReviewLikeSerializer
    permission_classes = [permissions.IsAuthenticated]

class StoriesCreateAPIView(generics.CreateAPIView):
    serializer_class = StoriesSerializer
    permission_classes = [permissions.IsAuthenticated]


class ArchiveItemAPIView(generics.ListAPIView):
    queryset = ArchiveItems.objects.all
    serializer_class = ArchiveItemSerializer
    permission_classes = [permissions.IsAuthenticated]


class NotsAPIView(generics.ListAPIView):
    queryset = Nots.objects.all()
    serializer_class = NotsSerializer

class PostListCreateAPIView(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        return {'request': self.request}

class PostRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    permission_classes = [permissions.IsAuthenticated, UserCheckPermissions]

class PostContentUpdateAPIView(generics.UpdateAPIView):
    queryset = PostContent.objects.all()
    serializer_class = PostContentSerializer
    permission_classes = [permissions.IsAuthenticated, UserCheckPermissions]

class PostLikeCreateAPIView(generics.CreateAPIView):
    serializer_class = PostLikeSerializer
    permission_classes = [permissions.IsAuthenticated]

class ReviewCreateAPIView(generics.CreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        return {'request': self.request}

class ReviewDeleteAPIView(generics.DestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated, UserCheckPermissions]

class ReviewLikeCreateAPIView(generics.CreateAPIView):
    serializer_class = ReviewLikeSerializer
    permission_classes = [permissions.IsAuthenticated]

class StoriesListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = StoriesSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Stories.objects.filter(user=self.request.user)

    def get_serializer_context(self):
        return {'request': self.request}

class StoriesRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Stories.objects.all()
    serializer_class = StoriesSerializer
    permission_classes = [permissions.IsAuthenticated, UserCheckPermissions]

class NotsListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = NotsSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Nots.objects.filter(user=self.request.user)

    def get_serializer_context(self):
        return {'request': self.request}

class NotsRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Nots.objects.all()
    serializer_class = NotsSerializer
    permission_classes = [permissions.IsAuthenticated, UserCheckPermissions]


class ArchiveItemListAPIView(generics.ListAPIView):
    serializer_class = ArchiveItemSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ArchiveItems.objects.filter(
            archive__user=self.request.user
        )

class FollowingCreateAPIView(generics.CreateAPIView):
    serializer_class = FollowingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_context(self):
        return {'request': self.request}

class FollowingDeleteAPIView(generics.DestroyAPIView):
    queryset = Following.objects.all()
    permission_classes = [permissions.IsAuthenticated, UserCheckPermissions]



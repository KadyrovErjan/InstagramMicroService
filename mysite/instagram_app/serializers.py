from rest_framework import serializers
from .models import *
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model
from django_rest_passwordreset.models import ResetPasswordToken

User = get_user_model()

class CustomRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('username', 'email', 'password')
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def validate_email(self, value):
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("Пользователь с таким email уже существует")
        return value

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("Пользователь с таким username уже существует")
        return value

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)

        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }

class CustomLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        password = data.get('password')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            raise serializers.ValidationError({"email": "Пользователь с таким email не найден"})

        if not user.check_password(password):
            raise serializers.ValidationError({"password": "Неверный пароль"})

        if not user.is_active:
            raise serializers.ValidationError("Пользователь не активен")

        self.context['user'] = user
        return data

    def to_representation(self, instance):
        user = self.context['user']
        refresh = RefreshToken.for_user(user)

        return {
            'user': {
                'email': user.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LogoutSerializer(serializers.Serializer):
    refresh = serializers.CharField()

    def validate(self, attrs):
        token = attrs.get('refresh')
        try:
            RefreshToken(token)
        except Exception:
            raise serializers.ValidationError({"refresh": "Невалидный токен"})
        return attrs


class VerifyResetCodeSerializer(serializers.Serializer):
    email = serializers.EmailField()
    reset_code = serializers.IntegerField()
    new_password = serializers.CharField(write_only=True, min_length=6)
    confirm_password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get('email')
        reset_code = data.get('reset_code')
        new_password = data.get('new_password')
        confirm_password = data.get('confirm_password')

        if new_password != confirm_password:
            raise serializers.ValidationError("Пароли не совпадают.")

        try:
            token = ResetPasswordToken.objects.get(user__email=email, key=str(reset_code))
        except ResetPasswordToken.DoesNotExist:
            raise serializers.ValidationError("Неверный код сброса или email.")

        data['user'] = token.user
        data['token'] = token
        return data

    def save(self):
        user = self.validated_data['user']
        token = self.validated_data['token']
        new_password = self.validated_data['new_password']

        user.set_password(new_password)
        user.save()

        # Удаляем использованный токен
        token.delete()

class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id','first_name', 'last_name', 'user_photo', 'is_offical']


class PostContentUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['content']

class PostForUserSerializer(serializers.ModelSerializer):
    post_content = PostContentUserSerializer(many=True, read_only=True)
    class Meta:
        model = Post
        fields = ['id', 'post_content']


class UserProfileDetailSerializer(serializers.ModelSerializer):
    author_post = PostForUserSerializer(many=True, read_only=True)
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'user_photo', 'age', 'bio', 'user_link', 'is_offical', 'close_account', 'date_registered', 'author_post']



class HashTagSerializer(serializers.ModelSerializer):
    class Meta:
        model = HashTag
        fields = ['hashtage_name']

class PostListSerializer(serializers.ModelSerializer):
    post_content = PostContentUserSerializer(many=True, read_only=True)
    class Meta:
        model = Post
        fields = ['id', 'post_content']


class PostDetailSerializer(serializers.ModelSerializer):
    author = UserProfileListSerializer()
    post_content =  PostContentUserSerializer(many=True, read_only=True)
    hashtag = HashTagSerializer()
    class Meta:
        model = Post
        fields = ['id', 'author', 'post_content', 'hashtag', 'description', 'created_date']


class PostCreateSerializer(serializers.ModelSerializer):
    post_content = PostContentUserSerializer(many=True, read_only=True)
    class Meta:
        model = Post
        fields = ['description', 'hashtag', 'people', 'post_content']

class FollowingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Following
        fields = ['following']

    def create(self, validated_data):
        user = self.context['request'].user
        following = validated_data['following']

        if user == following:
            raise serializers.ValidationError("Нельзя подписаться на себя")

        return Following.objects.create(
            follower=user,
            following=following
        )



class ArchiveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Archive
        fields = ['user']


class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ['id', 'description', 'hashtag', 'people', 'created_date']

    def create(self, validated_data):
        return Post.objects.create(
            author=self.context['request'].user,
            **validated_data
        )

class PostContentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostContent
        fields = ['id', 'post', 'content']

class PostLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostLike
        fields = ['id', 'post', 'like']

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'post', 'comment', 'parent', 'created_date']

    def create(self, validated_data):
        return Review.objects.create(
            user=self.context['request'].user,
            **validated_data
        )

class ReviewLikeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ReviewLike
        fields = ['id', 'review', 'like']


class StoriesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Stories
        fields = ['id', 'content', 'is_active']

    def create(self, validated_data):
        return Stories.objects.create(
            user=self.context['request'].user,
            **validated_data
        )


class NotsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Nots
        fields = ['id', 'music', 'description']

    def create(self, validated_data):
        return Nots.objects.create(
            user=self.context['request'].user,
            **validated_data
        )


class ArchiveItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArchiveItems
        fields = ['id', 'archive', 'stories']


class FollowingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Following
        fields = ['id', 'following']

    def create(self, validated_data):
        user = self.context['request'].user
        following = validated_data['following']

        if user == following:
            raise serializers.ValidationError("Нельзя подписаться на себя")

        return Following.objects.create(
            follower=user,
            following=following
        )
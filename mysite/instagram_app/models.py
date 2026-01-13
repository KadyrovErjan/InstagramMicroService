from django.contrib.auth.models import AbstractUser
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField
from rest_framework.exceptions import ValidationError


class UserProfile(AbstractUser):
    age = models.PositiveIntegerField(null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    user_photo = models.ImageField(upload_to='user_photo/', null=True, blank=True)
    user_link = models.URLField(null=True, blank=True)
    bio = models.TextField(null=True, blank=True)
    is_offical = models.BooleanField(default=False)
    close_account = models.BooleanField(default=False)
    date_registered = models.DateField(auto_now_add=True)

class Following(models.Model):
    following = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_following')
    follower = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='user_follower')
    created_date = models.DateField(auto_now_add=True)


class HashTag(models.Model):
    hashtage_name = models.CharField(max_length=30)

class Post(models.Model):
    hashtag = models.ManyToManyField(HashTag)
    description = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(null=True, blank=True)
    author = models.ForeignKey(UserProfile, on_delete=models.CASCADE, related_name='author_post')
    people = models.ManyToManyField(UserProfile, related_name='people_post')


class PostContent(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='post_content')
    content = models.FileField(upload_to='post_content/')


class PostLike(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    like = models.BooleanField(default =False)

class Review(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    comment = models.TextField(null=True, blank=True)
    parent = models.ForeignKey('self',on_delete=models.CASCADE, null=True, blank=True)
    created_date = models.DateField(auto_now_add=True)

    def clean(self):
        super().clean()
        if not self.follower and not self.following:
            raise ValidationError('Choose minimum one of (follower, following)!')


class ReviewLike(models.Model):
    review = models.ForeignKey(Review, on_delete=models.CASCADE)
    like = models.BooleanField(default=False)

class Nots(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)
    music = models.FileField(upload_to='nots_music/',null=True, blank=True)
    description = models.TextField(null=True, blank=True)

class Stories(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    content = models.FileField(upload_to='stories_content/')
    is_active = models.BooleanField(default=True)

class Archive(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

class ArchiveItems(models.Model):
    archive = models.ForeignKey(Archive, on_delete=models.CASCADE)
    stories = models.ForeignKey(Stories, on_delete=models.CASCADE)
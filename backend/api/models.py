
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    username = models.CharField(max_length=100)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    @property
    def profile(self):
        return Profile.objects.get(user=self)


class Profile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    full_name = models.CharField(
        max_length=1000,
        blank=True,
        default=""
    )

    bio = models.CharField(
        max_length=100,
        blank=True,
        default=""
    )

    image = models.ImageField(
        upload_to="user_images",
        default="default.jpg"
    )

    verified = models.BooleanField(default=False)

    def __str__(self):
        return self.user.username

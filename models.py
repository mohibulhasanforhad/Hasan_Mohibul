from django.db import models
from youtube_clone.storage import get_media_storage  # Make sure the import path matches your app structure


class Channel(models.Model):
    name = models.CharField(max_length=100)

    # Connected to dynamic media storage using storage=get_media_storage
    logo = models.ImageField(
        upload_to="channels/",
        blank=True,
        null=True,
        storage=get_media_storage
    )

    subscribers = models.IntegerField(default=0)
    verified = models.BooleanField(default=False)
    is_live = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Short(models.Model):
    channel = models.ForeignKey(
        Channel,
        on_delete=models.CASCADE,
        related_name="shorts",
        null=True,
        blank=True
    )
    title = models.CharField(max_length=200)
    description = models.TextField()

    # Connected to dynamic media storage using storage=get_media_storage
    thumbnail = models.ImageField(
        upload_to="thumbnails/",
        blank=True,
        null=True,
        storage=get_media_storage
    )

    # Connected to dynamic media storage using storage=get_media_storage
    video = models.FileField(
        upload_to="shorts/",
        blank=True,
        null=True,
        storage=get_media_storage
    )

    content_type = models.CharField(
        max_length=10,
        choices=[
            ("video", "Video"),
            ("short", "Short"),
        ],
        default="video"
    )
    views = models.IntegerField(default=0)
    likes = models.IntegerField(default=0)
    uploaded_time = models.CharField(
        max_length=50,
        default="1 day ago"
    )

    def __str__(self):
        return self.title

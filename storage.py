import os
from django.core.files.storage import FileSystemStorage
from storages.backends.s3boto3 import S3Boto3Storage

class LocalMediaStorage(FileSystemStorage):
    # Automatically uses MEDIA_ROOT and MEDIA_URL from settings.py
    pass

class S3MediaStorage(S3Boto3Storage):
    location = 'media'
    file_overwrite = False
    default_acl = None

BACKENDS = {
    "local": LocalMediaStorage,
    "s3": S3MediaStorage,
}

def get_media_storage():
    # Fetch storage type from environment variables, defaulting to local storage
    backend = os.getenv("MEDIA_STORAGE", "local").strip().lower()
    storage_class = BACKENDS.get(backend, LocalMediaStorage)
    return storage_class()

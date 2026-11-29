from django.db import models
from monoserver.models.fields import PrefixedPrimaryKeyField
from monoserver.models.choices import StorageType


class BaseTimestampModel(models.Model):

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class BaseFileModel(models.Model):
    id = PrefixedPrimaryKeyField(prefix="file")
    key = models.TextField()
    content_type = models.CharField(max_length=128, blank=True, null=True)
    size = models.IntegerField(default=0)
    checksum = models.CharField(max_length=128, blank=True, null=True)
    metadata = models.JSONField(default=dict)
    filename = models.TextField(blank=True, null=True)
    storage_type = models.CharField(
        max_length=16, default=StorageType.FILESYSTEM, choices=StorageType.choices
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

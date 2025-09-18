from storages.backends.s3boto3 import S3StaticStorage


class StaticStorage(S3StaticStorage):
    location = "static"


class MediaStorage(S3StaticStorage):
    location = "media"


STORAGES_PROD = {
    "staticfiles": {"BACKEND": f"{StaticStorage.__module__}.{StaticStorage.__name__}"},
    "default": {"BACKEND": f"{MediaStorage.__module__}.{MediaStorage.__name__}"},
}

STORAGES_DEV = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}


def get_storages(debug: bool) -> dict[str, dict[str, str]]:
    """Returns actual storages"""
    if debug:
        return STORAGES_DEV

    return STORAGES_PROD

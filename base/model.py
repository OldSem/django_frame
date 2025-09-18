import uuid

from django.db import models
from parler.managers import TranslatableManager
from parler.models import TranslatableModelMixin

# class BaseDbManager(models.Manager):
#     def get_queryset(self):
#         qs = super().get_queryset()
#
#         # if `use_db` is set on model use that for choosing the DB
#         if hasattr(self.model, "use_db"):
#             qs = qs.using(self.model.use_db)
#
#         return qs
#
#
# class BaseTranslatableManager(TranslatableManager):
#     def get_queryset(self):
#         qs = super().get_queryset()
#
#         # if `use_db` is set on model use that for choosing the DB
#         if hasattr(self.model, "use_db"):
#             qs = qs.using(self.model.use_db)
#
#         return qs

class UseDbMixin:
    def get_queryset(self):
        qs = super().get_queryset()
        if hasattr(self.model, "use_db"):
            qs = qs.using(self.model.use_db)
        return qs

class BaseDbManager(UseDbMixin, models.Manager):
    pass


class BaseTranslatableManager(UseDbMixin, TranslatableManager):
    pass


class BaseModel(models.Model):
    use_db = "default"
    objects = BaseDbManager()

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
        ordering = ["pk"]

    def __str__(self):
        return f"{self.pk}.{self.name}" if getattr(self, "name", None) else f"{self.pk}"


class BaseTranslatableModel(TranslatableModelMixin, BaseModel):
    objects = BaseTranslatableManager()

    class Meta:
        abstract = True
        ordering = ["pk"]

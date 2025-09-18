from parler_rest.serializers import TranslatableModelSerializerMixin
from rest_framework.serializers import ModelSerializer


class BaseSerializer(ModelSerializer):
    pass


class BaseReadSerializer(ModelSerializer):
    pass


class BaseTranslatableSerializer(TranslatableModelSerializerMixin, BaseSerializer):
    pass


class BaseTranslatableReadSerializer(TranslatableModelSerializerMixin, BaseReadSerializer):
    pass

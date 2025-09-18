from rest_framework import viewsets
from rest_framework.permissions import IsAdminUser


class BaseViewSet(viewsets.ModelViewSet):
    permission_classes = (IsAdminUser,)

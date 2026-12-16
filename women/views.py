from rest_framework import generics

from .models import Women
from .serializers import WomenSerializer


class WomenAPIView(generics.ListAPIView):
    """Read-only эндпоинт: GET /api/v1/womenlist/ возвращает JSON-список."""

    queryset = Women.objects.select_related('cat').all()
    serializer_class = WomenSerializer

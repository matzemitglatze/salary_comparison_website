from rest_framework import viewsets
from .models import Language
from .serializers import LanguageSerializer


class LanguageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint for languages
    """
    queryset = Language.objects.filter(is_active=True)
    serializer_class = LanguageSerializer

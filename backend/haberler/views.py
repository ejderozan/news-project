from rest_framework import generics
from .models import Haber
from .serializers import HaberSerializer

class HaberListesi(generics.ListAPIView):
    queryset = Haber.objects.all().order_by('-eklenme_tarihi') # En yeni haber en üstte
    serializer_class = HaberSerializer
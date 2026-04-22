from rest_framework import serializers
from .models import Haber

class HaberSerializer(serializers.ModelSerializer):
    class Meta:
        model = Haber
        fields = '__all__' # Tüm alanları (id, baslik, link, tarih) paketle
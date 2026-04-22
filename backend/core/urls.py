from django.contrib import admin
from django.urls import path
from haberler.views import HaberListesi

urlpatterns = [
    path('admin/', admin.site.urls), # Buradaki urls kısmını düzelttik
    path('api/haberler/', HaberListesi.as_view(), name='haber-listesi'),
]
from django.db import models

# Haberlerimizi saklayacağımız tablo yapısı
class Haber(models.Model):
    baslik = models.CharField(max_length=500)  # Haber başlığı için 500 karakterlik yer ayırdık
    link = models.URLField(max_length=1000)   # Haberin internet adresi
    eklenme_tarihi = models.DateTimeField(auto_now_add=True) # Botun haberi çektiği zamanı otomatik kaydeder

    def __str__(self):
        return self.baslik
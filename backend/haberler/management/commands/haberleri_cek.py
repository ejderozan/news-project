from django.core.management.base import BaseCommand
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from haberler.models import Haber # Veritabanı modelimiz

class Command(BaseCommand):
    help = 'Hacker News haberlerini çeker ve veritabanına kaydeder'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Bot başlatılıyor...'))

        chrome_options = Options()
        chrome_options.add_argument("--headless")
        chrome_options.add_argument("--no-sandbox")
        chrome_options.add_argument("--disable-dev-shm-usage")

        # Docker üzerindeki Chrome'a bağlanıyoruz
        driver = webdriver.Remote(
            command_executor='http://chrome:4444/wd/hub',
            options=chrome_options
        )

        try:
            driver.get("https://news.ycombinator.com/")
            self.stdout.write(f"Siteye girildi: {driver.title}")

            # Haber başlıklarını seçiyoruz
            basliklar = driver.find_elements(By.CSS_SELECTOR, ".titleline > a")[:10]

            for baslik in basliklar:
                text = baslik.text
                link = baslik.get_attribute("href")
                
                # Veritabanına kayıt işlemi (Varsa geç, yoksa ekle)
                obj, created = Haber.objects.get_or_create(
                    baslik=text, 
                    link=link
                )
                
                if created:
                    self.stdout.write(self.style.SUCCESS(f"YENİ KAYIT: {text}"))
                else:
                    self.stdout.write(f"Zaten var: {text}")
            
            self.stdout.write(self.style.SUCCESS('İşlem başarıyla tamamlandı!'))

        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Hata oluştu: {e}"))
        
        finally:
            driver.quit()
# Test Notları

Otomatik testler `tests/test_api.py` dosyasındadır ve pytest ile çalıştırılır:

```bash
python -m pytest
```

Test istemcisi her test için geçici bir SQLite veritabanı kullanır. Böylece
testler uygulamanın yerel `instance/chefora.sqlite3` veritabanına dokunmaz.

Test senaryoları:

- Tarif oluşturma, listeleme, detay görüntüleme, güncelleme ve silme
- Kısmi güncellemenin diğer tarif alanlarını koruması
- Geçersiz veya eksik tarif alanlarının reddedilmesi
- Olmayan tarifler için `404` yanıtı
- JSON olmayan içerik türlerinin reddedilmesi

Bu dosya test senaryolarını açıklar; testlerin çalıştırıldığına veya geçtiğine
dair sonuç bildirmez.

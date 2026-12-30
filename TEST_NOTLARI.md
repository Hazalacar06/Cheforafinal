# T1–T10 Test Notları

Testleri proje kökünde `python -m pytest -q` komutuyla çalıştırın. API
senaryoları `tests/test_api.py` içinde, her test için ayrı geçici SQLite
veritabanıyla yürütülür.

| Senaryo | Girdi | Beklenen sonuç | Gerçekleşen sonuç | Geçti/Kaldı |
| --- | --- | --- | --- | --- |
| T1 — Boş liste | Kayıt yokken `GET /api/recipes` | `200`; yanıt JSON boş dizi `[]` | `200`; JSON yanıtı `[]` | Geçti |
| T2 — Kayıt oluşturma | Geçerli JSON ile `POST /api/recipes` | `201`; yanıtta yeni tarifin `id` ve alanları | `201`; JSON tarif nesnesi, `id`, ad ve kategori döndü | Geçti |
| T3 — Zorunlu alan eksik | `name` olmadan POST | `400`; JSON hata yanıtı | `400`; JSON `error` alanı döndü | Geçti |
| T4 — Olmayan tarifi getirme | `GET /api/recipes/9999` | `404`; JSON hata yanıtı | `404`; JSON yanıtı döndü | Geçti |
| T5 — Güncelleme ve tekrar okuma | Tarif oluştur, PUT ile kategoriyi değiştir, ardından GET | PUT ve GET `200`; yeni kategori görünür | PUT ve GET `200`; GET yeni kategoriyi döndürdü | Geçti |
| T6 — Silme | DELETE ve aynı ID ile GET | DELETE `204` ve boş gövde; sonraki GET `404` | DELETE `204`, boş gövde; GET `404` | Geçti |
| T7 — Büyük/küçük harfe duyarsız arama | `?q=` ile farklı harf büyüklükleri ve Türkçe I/İ/ı/ş/ğ aramaları | `200`; ad eşleşmeleri JSON dizisinde döner | 7 arama girdisinin tamamı beklenen tarif adlarını döndürdü | Geçti |
| T8 — Veritabanı kalıcılığı | Kayıt oluştur, aynı DB yoluyla uygulamayı yeniden oluştur, tarifi oku | Önceki kayıt korunur ve tekrar okunur | Yeniden oluşturulan uygulama tarifi aynı ID ile okudu | Geçti |
| T9 — Bozuk JSON | Geçersiz JSON gövdesiyle POST | `400`; JSON hata yanıtı | `400`; JSON `error` alanı döndü | Geçti |
| T10 — API ana sayfası | `GET /` | `200`; JSON API adı ve endpoint listesi | `200`; ad ve endpoint listesi bulundu | Geçti |

Son doğrulama komutu: `python -m pytest -q` — **34 passed**. Beş senaryo
ekran görüntüsü mevcut hâliyle korunmuştur; bu çalışmada yeni ekran görüntüsü
üretilmemiştir.

Not: Çalışma alanında BPR281'in resmi şartname dosyası bulunmadığından, T1–T10
eşlemesi projede istenen REST davranışlarına göre yapılmıştır. Resmi dokümandaki
senaryo tanımları farklıysa bu tablo ve testler o dokümana göre güncellenmelidir.

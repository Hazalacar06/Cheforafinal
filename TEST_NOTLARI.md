# Pytest Senaryo Notları

Bu liste `tests/test_api.py` içindeki 34 pytest vakasına göre hazırlanmıştır.
Parametreli testlerin her parametresi ayrı vaka olarak numaralandırılmıştır.
İstek gövdeleri, yanıt kodları ve beklenen sonuçlar ilgili testteki girdiler
ve assertion'larla sınırlıdır.

Çalıştırma:

```bash
python -m pytest -q
```

| No. | Test edilen endpoint/özellik | Gönderilen girdi | Beklenen HTTP durum kodu | Beklenen sonuç |
| ---: | --- | --- | --- | --- |
| 01 | `GET /` — API bilgisi | İstek gövdesi yok | `200` | JSON; `name` Chefora REST API, `version` 1.0.0, açıklama dolu ve endpoint listesinde GET/POST/PUT/DELETE mevcut |
| 02 | CRUD yaşam döngüsü | Geçerli tarif POST; liste GET; `id=1` detay GET; PATCH `{"category":"Ana yemek"}`; DELETE; silinen ID'ye GET | POST `201`; liste/detay/PATCH `200`; DELETE `204`; son GET `404` | Oluşturma `Location: /api/recipes/1` döndürür; liste JSON dizisidir; tarif alanları doğru; PATCH kategori bilgisini günceller; DELETE gövdesizdir |
| 03 | T1 — Boş liste | Kayıt yokken `GET /api/recipes` | `200` | JSON yanıtı boş dizi `[]` |
| 04 | T2 — Geçerli tarif oluşturma | `recipe_data()` ile `POST /api/recipes` | `201` | JSON tarif nesnesinde `id=1`, beklenen `name` ve `category` bulunur |
| 05 | T3 — Zorunlu alan eksik | `recipe_data()` içinden `name` kaldırılarak POST | `400` | JSON yanıtta `error` anahtarı bulunur |
| 06 | T4 — Olmayan tarifi getirme | `GET /api/recipes/9999` | `404` | JSON yanıtı döner |
| 07 | T5 — PUT ile kategori güncelleme | Tarif oluştur; PUT ile `category="Ev yemeği"` gönder; ardından GET | PUT `200`; GET `200` | GET yanıtındaki kategori `Ev yemeği` olur |
| 08 | T6 — Tarifi silme | Tarif oluştur; DELETE; aynı ID ile GET | DELETE `204`; GET `404` | DELETE gövdesi boştur; sonraki GET bulunamadı yanıtı verir |
| 09 | T7 — Tarif adı araması | `q=mErCiMeK`; beş ad arasından arama | `200` | JSON dizisindeki adlar yalnızca `Mercimek çorbası` |
| 10 | T7 — Tarif adı araması (Türkçe I) | `q=ışık`; beş ad arasından arama | `200` | JSON dizisindeki adlar `Işık` |
| 11 | T7 — Tarif adı araması (Türkçe I) | `q=IŞIK`; beş ad arasından arama | `200` | JSON dizisindeki adlar `Işık` |
| 12 | T7 — Tarif adı araması (İ) | `q=istanbul`; beş ad arasından arama | `200` | JSON dizisindeki adlar `İstanbul` |
| 13 | T7 — Tarif adı araması (İ) | `q=İSTANBUL`; beş ad arasından arama | `200` | JSON dizisindeki adlar `İstanbul` |
| 14 | T7 — Tarif adı parçası araması | `q=şık`; beş ad arasından arama | `200` | JSON dizisindeki adlar sırasıyla `Şık Tasarım`, `Işık` |
| 15 | T7 — Tarif adı araması (Ğ) | `q=DAĞ`; beş ad arasından arama | `200` | JSON dizisindeki adlar `Dağ Aracı` |
| 16 | T8 — Veritabanı kalıcılığı | Tarif oluştur; aynı veritabanı yolu ile uygulamayı yeniden oluştur; yeni uygulamada tarif GET | GET `200` | Kayıt yeniden oluşturulan uygulamadan aynı ID ile okunur ve adı korunur |
| 17 | T9 — Bozuk JSON | `Content-Type: application/json`, gövde `{"name": ` ile POST | `400` | JSON yanıtta `error` anahtarı bulunur |
| 18 | T10 — API ana sayfası | `GET /` | `200` | JSON yanıtında API adı ve `/api/recipes` yolunu içeren endpoint listesi bulunur |
| 19 | Tarif doğrulama: boş ad | `name=""` olan tarif POST'u | `400` | JSON hata yanıtında `error` bulunur |
| 20 | Tarif doğrulama: boş kategori | `category=""` olan tarif POST'u | `400` | JSON hata yanıtında `error` bulunur |
| 21 | Tarif doğrulama: boş malzeme listesi | `ingredients=[]` olan tarif POST'u | `400` | JSON hata yanıtında `error` bulunur |
| 22 | Tarif doğrulama: boş talimat | `instructions="  "` olan tarif POST'u | `400` | JSON hata yanıtında `error` bulunur |
| 23 | Tarif doğrulama: negatif hazırlama süresi | `preparation_time=-1` olan tarif POST'u | `400` | JSON hata yanıtında `error` bulunur |
| 24 | Tarif doğrulama: boolean hazırlama süresi | `preparation_time=True` olan tarif POST'u | `400` | JSON hata yanıtında `error` bulunur |
| 25 | Tarif doğrulama: tam sayı olmayan hazırlama süresi | `preparation_time=2.5` olan tarif POST'u | `400` | JSON hata yanıtında `error` bulunur |
| 26 | Tarif doğrulama: kategori alanı eksik | `category` kaldırılmış tarif POST'u | `400` | Hata mesajında `category` bulunur |
| 27 | PUT doğrulaması: zorunlu alanlar eksik | Önce tarif oluştur; sonra yalnızca `{"name":"Yeni ad"}` ile PUT | `400` | PUT tüm zorunlu tarif alanları olmadan reddedilir; hata mesajında tüm alanların gönderilmesi gerektiği belirtilir |
| 28 | PUT ile tam tarif güncelleme ve GET | Tarif oluştur; yeni ad, kategori, malzemeler ve hazırlama süresiyle PUT; sonra GET | PUT `200`; GET `200` | Yanıtta yeni ad/kategori/hazırlama süresi; GET yanıtında yeni malzemeler bulunur |
| 29 | Özel porsiyon sayısı | `servings=4` ile tarif POST'u | `201` | JSON yanıttaki `recipe.servings` değeri `4` |
| 30 | Porsiyon doğrulama | Ayrı POST denemelerinde `servings` değerleri `0`, `-1`, `True`, `2.5` | Her POST için `400` | Geçersiz porsiyon değerleri reddedilir |
| 31 | Olmayan tarife erişim | `GET /api/recipes/999` | `404` | JSON yanıtta `error` anahtarı bulunur |
| 32 | JSON içerik türü zorunluluğu | JSON görünümlü metin gövdesi, `Content-Type: text/plain` ile POST | `400` | JSON hata yanıtında `error` bulunur |
| 33 | Eski veritabanı şeması migration'ı | Eski sütun adlarıyla SQLite tablosu oluşturup uygulamayı başlat; sonra `GET /api/recipes/1` | GET `200` | Mevcut tarif okunur; ad, `Genel` kategorisi, hazırlama süresi ve `servings=4` korunmuş/değerlenmiş olur |
| 34 | `servings` varsayılanı için şema migration'ı | `servings` sütunu varsayılanı olmayan SQLite tablosu oluştur; uygulamayı başlat; mevcut kaydı GET et ve yeni tarifi `servings` olmadan POST et | GET `200`; POST `201` | Eski kaydın `servings=3` değeri korunur; yeni tarifin `servings` değeri `1` olur |

Veritabanı migration testlerinde ayrıca bir HTTP durum kodu yoktur; tabloda
belirtilen kodlar migration sonrasında testin yaptığı HTTP isteklerine aittir.

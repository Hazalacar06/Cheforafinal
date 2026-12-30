# Pytest Senaryo Notları

Bu tablo `tests/test_api.py` içindeki 34 pytest vakasını izler. Parametreli
arama ve alan doğrulama testlerinin her değeri ayrı test vakası olarak
numaralandırılmıştır. Gerçekleşen sonuçlar test assertion'larının kapsadığı
durumlarla sınırlıdır.

Çalıştırma komutu:

```bash
python -m pytest -q
```

| No. | Test edilen endpoint/özellik | Gönderilen girdi | Beklenen HTTP durum kodu | Beklenen sonuç | Gerçekleşen Sonuç | Karar |
| ---: | --- | --- | --- | --- | --- | --- |
| 01 | `GET /` — API bilgisi | İstek gövdesi yok | `200` | JSON; API adı, `1.0.0` sürümü, dolu açıklama ve GET/POST/PUT/DELETE endpointleri | Test assertion'ları JSON yanıtını, adı, sürümü, açıklamayı ve dört metodu doğruladı | Geçti |
| 02 | CRUD yaşam döngüsü | Geçerli tarif POST; liste GET; `id=1` detay GET; PATCH `{"category":"Ana yemek"}`; DELETE; silinen ID'ye GET | POST `201`; liste/detay/PATCH `200`; DELETE `204`; son GET `404` | `Location` başlığı, tarif alanları, JSON dizi liste, güncellenmiş kategori ve boş DELETE gövdesi | Tüm durum kodu ve alan assertion'ları geçti; DELETE sonrası GET `404` oldu | Geçti |
| 03 | T1 — Boş liste | Kayıt yokken `GET /api/recipes` | `200` | JSON boş dizisi `[]` | Yanıt `200`, JSON ve `[]` assertion''larını geçti | Geçti |
| 04 | T2 — Geçerli tarif oluşturma | `recipe_data()` ile `POST /api/recipes` | `201` | JSON tarif nesnesinde `id=1`, beklenen ad ve kategori | `201` ve JSON; `id`, `name`, `category` assertion'ları geçti | Geçti |
| 05 | T3 — Zorunlu alan eksik | `recipe_data()` içinden `name` kaldırılarak POST | `400` | JSON hata yanıtında `error` anahtarı | `400`, JSON ve `error` assertion'ları geçti | Geçti |
| 06 | T4 — Olmayan tarifi getirme | `GET /api/recipes/9999` | `404` | JSON yanıtı | `404` ve JSON assertion'ları geçti | Geçti |
| 07 | T5 — PUT ile kategori güncelleme | Tarif oluştur; PUT ile `category="Ev yemeği"` gönder; ardından GET | PUT `200`; GET `200` | GET yanıtında yeni kategori | Her iki istek `200`; kategori `Ev yemeği` assertion'ı geçti | Geçti |
| 08 | T6 — Tarifi silme | Tarif oluştur; DELETE; aynı ID ile GET | DELETE `204`; GET `404` | DELETE gövdesi boş; kayıt sonraki GET'te bulunmaz | `204`, boş gövde ve `404` assertion'ları geçti | Geçti |
| 09 | T7 — Tarif adı araması | `q=mErCiMeK`; beş tarif adı oluşturulmuş | `200` | Eşleşen ad listesi `["Mercimek çorbası"]` | Dönen ad listesi beklenen tek öğeyle eşleşti | Geçti |
| 10 | T7 — Tarif adı araması (Türkçe I) | `q=ışık`; beş tarif adı oluşturulmuş | `200` | Eşleşen ad listesi `["Işık"]` | Dönen ad listesi beklenen tek öğeyle eşleşti | Geçti |
| 11 | T7 — Tarif adı araması (Türkçe I) | `q=IŞIK`; beş tarif adı oluşturulmuş | `200` | Eşleşen ad listesi `["Işık"]` | Dönen ad listesi beklenen tek öğeyle eşleşti | Geçti |
| 12 | T7 — Tarif adı araması (İ) | `q=istanbul`; beş tarif adı oluşturulmuş | `200` | Eşleşen ad listesi `["İstanbul"]` | Dönen ad listesi beklenen tek öğeyle eşleşti | Geçti |
| 13 | T7 — Tarif adı araması (İ) | `q=İSTANBUL`; beş tarif adı oluşturulmuş | `200` | Eşleşen ad listesi `["İstanbul"]` | Dönen ad listesi beklenen tek öğeyle eşleşti | Geçti |
| 14 | T7 — Tarif adı parçası araması | `q=şık`; beş tarif adı oluşturulmuş | `200` | Eşleşen ad listesi `["Şık Tasarım", "Işık"]` | Dönen ad listesi beklenen iki öğe ve sırayla eşleşti | Geçti |
| 15 | T7 — Tarif adı araması (Ğ) | `q=DAĞ`; beş tarif adı oluşturulmuş | `200` | Eşleşen ad listesi `["Dağ Aracı"]` | Dönen ad listesi beklenen tek öğeyle eşleşti | Geçti |
| 16 | T8 — Veritabanı kalıcılığı | Tarif oluştur; aynı DB yolu ile uygulamayı yeniden oluştur; yeni uygulamada tarif GET | GET `200` | Kayıt aynı ID ve adla okunur | Yeniden oluşturulan uygulamadan GET `200`; ad assertion'ı geçti | Geçti |
| 17 | T9 — Bozuk JSON | `Content-Type: application/json`, gövde `{"name": ` ile POST | `400` | JSON yanıtta `error` anahtarı | `400`, JSON ve `error` assertion'ları geçti | Geçti |
| 18 | T10 — API ana sayfası | `GET /` | `200` | JSON API adı ve `/api/recipes` yolunu içeren endpoint listesi | `200`, JSON, API adı ve endpoint yolu assertion'ları geçti | Geçti |
| 19 | Tarif doğrulama: boş ad | `name=""` olan geçerli tarif gövdesiyle POST | `400` | JSON hata yanıtında `error` | `400` ve `error` assertion'ları geçti | Geçti |
| 20 | Tarif doğrulama: boş kategori | `category=""` olan geçerli tarif gövdesiyle POST | `400` | JSON hata yanıtında `error` | `400` ve `error` assertion'ları geçti | Geçti |
| 21 | Tarif doğrulama: boş malzeme listesi | `ingredients=[]` olan geçerli tarif gövdesiyle POST | `400` | JSON hata yanıtında `error` | `400` ve `error` assertion'ları geçti | Geçti |
| 22 | Tarif doğrulama: boş talimat | `instructions="  "` olan geçerli tarif gövdesiyle POST | `400` | JSON hata yanıtında `error` | `400` ve `error` assertion'ları geçti | Geçti |
| 23 | Tarif doğrulama: negatif hazırlama süresi | `preparation_time=-1` olan geçerli tarif gövdesiyle POST | `400` | JSON hata yanıtında `error` | `400` ve `error` assertion'ları geçti | Geçti |
| 24 | Tarif doğrulama: boolean hazırlama süresi | `preparation_time=True` olan geçerli tarif gövdesiyle POST | `400` | JSON hata yanıtında `error` | `400` ve `error` assertion'ları geçti | Geçti |
| 25 | Tarif doğrulama: tam sayı olmayan hazırlama süresi | `preparation_time=2.5` olan geçerli tarif gövdesiyle POST | `400` | JSON hata yanıtında `error` | `400` ve `error` assertion'ları geçti | Geçti |
| 26 | Tarif doğrulama: kategori alanı eksik | `category` kaldırılmış tarif POST'u | `400` | Hata mesajında `category` | `400`; hata mesajı `category` içeriyor assertion'ı geçti | Geçti |
| 27 | PUT doğrulaması: zorunlu alanlar eksik | Tarif oluştur; yalnızca `{"name":"Yeni ad"}` ile PUT | `400` | PUT reddedilir; hata mesajında tüm tarif alanlarının gerektiği belirtilir | `400`; hata mesajı assertion'ı geçti | Geçti |
| 28 | PUT ile tam tarif güncelleme ve GET | Tarif oluştur; yeni ad, kategori, `["havuç","patates"]` malzemeleri ve `25` hazırlama süresiyle PUT; sonra GET | PUT `200`; GET `200` | Yanıtta yeni ad/kategori/süre; GET yanıtında yeni malzemeler | İki durum kodu ve ad, kategori, süre, malzeme assertion'ları geçti | Geçti |
| 29 | Özel porsiyon sayısı | `servings=4` ile tarif POST'u | `201` | JSON `recipe.servings` değeri `4` | `201`, JSON ve `servings=4` assertion'ları geçti | Geçti |
| 30 | Porsiyon doğrulama | Ayrı POST denemelerinde `servings`: `0`, `-1`, `True`, `2.5` | Her POST için `400` | Dört geçersiz değer de reddedilir | Döngüdeki dört POST'un her biri `400` döndürdü | Geçti |
| 31 | Olmayan tarife erişim | `GET /api/recipes/999` | `404` | JSON yanıtta `error` anahtarı | `404` ve `error` assertion'ları geçti | Geçti |
| 32 | JSON içerik türü zorunluluğu | JSON görünümlü metin gövdesi, `Content-Type: text/plain` ile POST | `400` | JSON hata yanıtında `error` | `400` ve `error` assertion'ları geçti | Geçti |
| 33 | Eski veritabanı şeması migration'ı | Eski sütun adlarıyla SQLite tablosu ve kayıt oluştur; uygulamayı başlat; `GET /api/recipes/1` | GET `200` | Tarif okunur; ad, `Genel` kategorisi, hazırlama süresi ve `servings=4` assertion'ları geçer | GET `200`; dört tarif alanı assertion'ı geçti | Geçti |
| 34 | `servings` varsayılanı migration'ı | Varsayılanı olmayan `servings` sütunlu DB oluştur; uygulamayı başlat; mevcut kaydı GET et ve yeni tarifi `servings` olmadan POST et | GET `200`; POST `201` | Eski kayıtta `servings=3`, yeni kayıtta `servings=1` | GET `200`, eski değer `3`; POST `201`, yeni değer `1` assertion'ları geçti | Geçti |

Son çalıştırmada `python -m pytest -q` sonucu: **34 passed**. Migration
senaryolarındaki HTTP kodları, migration sonrasında test edilen GET/POST
isteklerine aittir; şema işleminin kendisi HTTP endpoint değildir.

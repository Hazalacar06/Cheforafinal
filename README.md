# Chefora

Chefora, yemek tariflerini yönetmek için Python 3.11+, Flask ve SQLite ile
hazırlanmış JSON tabanlı bir REST API'dir. Tarayıcı arayüzü içermez.

## Amaç ve hedef kullanıcı

Proje, tarifleri JSON API üzerinden kaydetmek, listelemek, aramak, görüntülemek,
güncellemek ve silmek için hazırlanmıştır. Tariflerini düzenli tutmak isteyen
ev kullanıcıları ile REST API/Flask istemcisi geliştiren öğrenciler ve
geliştiriciler hedeflenir.

## Teknoloji seçimleri

- **Python 3.11+:** Okunabilir sözdizimi ve standart kütüphanedeki `sqlite3`
  modülüyle API ve veritabanı işlemlerini az ek bağımlılıkla uygulamayı sağlar.
- **Flask:** Küçük bir JSON REST API için route ve istek/yanıt işlemlerini
  doğrudan tanımlayan hafif bir web çerçevesidir. Flask test istemcisi HTTP
  uç noktalarını uygulama sunucusu başlatmadan sınamaya yarar.
- **SQLite:** Ayrı bir veritabanı sunucusu gerektirmeyen dosya tabanlı kalıcılık
  sağlar.
- **pytest:** API davranışlarını otomatik testlerle doğrulamak için kullanılır.

## Kurulum ve çalıştırma

Python 3.11 veya üzeri kurulu olmalıdır. Proje kök dizininde:

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Windows PowerShell'de sanal ortamı etkinleştirmek için
`.venv\Scripts\Activate.ps1` komutunu kullanabilirsiniz.

API varsayılan olarak `http://127.0.0.1:5000` adresinde çalışır. SQLite
veritabanı ilk çalıştırmada `instance/chefora.sqlite3` konumunda oluşturulur.
Uygulamayı `create_app({"DATABASE": "/tam/yol/chefora.sqlite3"})` ile
başlatırken veritabanı yolu özelleştirilebilir. `python app.py` geliştirme
sunucusunu başlatır.

## Tarif modeli

| Alan | Tür | Kurallar |
| --- | --- | --- |
| `name` | string | Boş olamaz, en fazla 150 karakter |
| `category` | string | Boş olamaz, en fazla 100 karakter |
| `ingredients` | string[] | En az bir boş olmayan malzeme içermeli |
| `instructions` | string | Boş olamaz |
| `preparation_time` | integer | 0 veya daha büyük |
| `servings` | integer | İsteğe bağlı; en az 1, varsayılan `1` |

Yanıtlardaki tarif nesnesinde ayrıca `id`, `created_at` ve `updated_at` alanları
bulunur. Tarih/saat değerleri SQLite UTC zaman damgası metinleridir.

## Uç noktalar

JSON gövdeli isteklerde `Content-Type: application/json` başlığı kullanılmalıdır.

| Metot | Yol | Açıklama |
| --- | --- | --- |
| `POST` | `/api/recipes` | Tarif oluşturur; `201` ve `Location` başlığı döndürür |
| `GET` | `/api/recipes` | Tarifleri JSON dizisi olarak döndürür; `?q=metin` tarif adında büyük/küçük harfe duyarsız arama yapar |
| `GET` | `/api/recipes/<id>` | Tarif detayını `recipe` alanı içinde döndürür |
| `PUT` | `/api/recipes/<id>` | Gerekli tarif alanlarıyla tarifi tamamen günceller |
| `DELETE` | `/api/recipes/<id>` | Tarifi siler; başarılı işlemde gövdesiz `204` döndürür |
| `PATCH` | `/api/recipes/<id>` | Yalnızca gönderilen alanları günceller |

`GET /` API adı, sürümü, açıklaması ve endpoint listesini JSON olarak döndürür.
Bulunmayan kaynaklar `404`, geçersiz istekler `400` ve desteklenmeyen HTTP
metotları `405` durum kodu döndürür. Hata gövdesi
`{"error": {"message": "..."}}` biçimindedir.

## Arama

```bash
curl -G http://127.0.0.1:5000/api/recipes \
  --data-urlencode "q=mercimek"
```

`q`, tarif adında (name) parça araması yapar ve büyük/küçük harf farkını yok
sayar. Örneğin `?q=IŞIK`, `Işık` adlı tarifi eşleştirir. Parametre boş veya
yoksa tüm tarifler listelenir. Liste yanıtı doğrudan JSON dizisidir; hiç kayıt
yoksa `[]` döner.

## JSON istek ve yanıt örnekleri

### Tarif oluşturma

İstek (`servings` isteğe bağlıdır; gönderilmezse `1` olur):

```json
{
  "name": "Mercimek çorbası",
  "category": "Çorba",
  "ingredients": ["1 su bardağı kırmızı mercimek", "1 adet soğan"],
  "instructions": "Malzemeleri pişirip blenderdan geçirin.",
  "preparation_time": 35,
  "servings": 4
}
```

`POST /api/recipes` başarılı olduğunda `201 Created` döner. Aşağıdaki
yanıttaki kimlik ve zaman damgaları örnek değerlerdir:

```json
{
  "recipe": {
    "id": 1,
    "name": "Mercimek çorbası",
    "category": "Çorba",
    "ingredients": ["1 su bardağı kırmızı mercimek", "1 adet soğan"],
    "instructions": "Malzemeleri pişirip blenderdan geçirin.",
    "preparation_time": 35,
    "servings": 4,
    "created_at": "2026-12-30 12:00:00",
    "updated_at": "2026-12-30 12:00:00"
  }
}
```

### Tarif listeleme ve detay

`GET /api/recipes` yanıtı bir JSON dizisidir:

```json
[
  {
    "id": 1,
    "name": "Mercimek çorbası",
    "category": "Çorba",
    "ingredients": ["1 su bardağı kırmızı mercimek", "1 adet soğan"],
    "instructions": "Malzemeleri pişirip blenderdan geçirin.",
    "preparation_time": 35,
    "servings": 4,
    "created_at": "2026-12-30 12:00:00",
    "updated_at": "2026-12-30 12:00:00"
  }
]
```

`GET /api/recipes/1` aynı tarif nesnesini `{"recipe": ...}` zarfında döndürür.

### Tarif güncelleme

`PUT` gerekli düzenlenebilir alanların tamamını alır (`servings` gönderilmezse
`1` kullanılır); `PATCH` yalnızca değiştirilecek alanları alır. Örnek PATCH:

```http
PATCH /api/recipes/1
Content-Type: application/json
```

```json
{"category": "Ana yemek"}
```

Başarılı PUT/PATCH isteği `200 OK` ve güncellenmiş `{"recipe": ...}` yanıtı
döndürür.

### Tarif silme

`DELETE /api/recipes/1` başarılı olduğunda `204 No Content` ve boş yanıt
gövdesi döndürür.

## Testler

```bash
python -m pytest
```

Testler geçici SQLite veritabanı kullanır; varsayılan veritabanını değiştirmez.
Test kapsamı ve çalışma notları için [TEST_NOTLARI.md](TEST_NOTLARI.md)
dosyasına bakın.

## GitHub

Repository: [Hazalacar06/Cheforafinal](https://github.com/Hazalacar06/Cheforafinal)

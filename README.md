# Chefora

Chefora, yemek tariflerini yönetmek için Python 3.11+, Flask ve SQLite ile
hazırlanmış JSON tabanlı bir REST API'dir. Tarayıcı arayüzü içermez.

## Kurulum ve çalıştırma

```bash
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

API varsayılan olarak `http://127.0.0.1:5000` adresinde çalışır. SQLite
veritabanı ilk çalıştırmada `instance/chefora.sqlite3` konumunda oluşturulur.
Uygulamayı `create_app({"DATABASE": "/tam/yol/chefora.sqlite3"})` ile
başlatırken veritabanı yolu özelleştirilebilir.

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

Tüm tarif uç noktalarının öneki `/api/recipes` şeklindedir. JSON gönderen
isteklerde `Content-Type: application/json` başlığı kullanılmalıdır.

| Metot | Yol | Açıklama |
| --- | --- | --- |
| `POST` | `/api/recipes` | Tarif oluşturur; `201` ve `Location` başlığı döndürür |
| `GET` | `/api/recipes` | Tarifleri JSON dizisi olarak döndürür; `?q=metin` tarif adında büyük/küçük harfe duyarsız arama yapar |
| `GET` | `/api/recipes/<id>` | Tarif detayını döndürür |
| `PUT` | `/api/recipes/<id>` | Tarifin tüm düzenlenebilir alanlarını değiştirir |
| `PATCH` | `/api/recipes/<id>` | Gönderilen alanları değiştirir |
| `DELETE` | `/api/recipes/<id>` | Tarifi siler; başarılı işlemde `204` döndürür |

Arama örneği:

```bash
curl -G http://127.0.0.1:5000/api/recipes \
  --data-urlencode "q=mercimek"
```

Tarif listeleme yanıtı doğrudan JSON dizisidir. Boş liste `[]` döner; `q`
parametresi boş veya yoksa tüm tarifler listelenir.

İstek örneği:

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

Hatalar `{"error": {"message": "..."}}` biçiminde JSON yanıtı verir. Geçersiz
istekler `400`, bulunmayan tarifler `404` döndürür.

## Testler

```bash
python -m pytest
```

Testler geçici SQLite veritabanı kullanır; varsayılan veritabanını değiştirmez.
Test kapsamı ve çalışma notları için [TEST_NOTLARI.md](TEST_NOTLARI.md)
dosyasına bakın.

## GitHub

Repository: https://github.com/Hazalacar06/Cheforafinal

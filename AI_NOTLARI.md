# AI Kullanım Notları

Bu dosyada yalnızca bu konuşmada gerçekten gönderilmiş kullanıcı istemleri
yer alır. Aşağıdaki istemler metin olarak korunmuştur; yanıt özetleri ve
uygulama kararları ise bu projede yapılan değişiklikleri kaydeder. “Uygulandı”
ifadesi teknik kararın durumudur, kullanıcıdan ayrıca onay alındığı iddiası
değildir.

## Kullanılan istemler

### İstem 1 — Proje iskeleti ve CRUD API

**Tam metin:**

```text
Chefora adlı bir yemek tarifi yönetim REST API projesi geliştireceğim.

Teknolojiler:

- Python 3.11+
- Flask
- SQLite
- Pytest
Bu proje bir web sitesi değil, JSON tabanlı REST API olacaktır.

Öncelikle proje için gerekli klasör ve dosya yapısını oluştur:

- app.py
- db.py
- schema.sql
- requirements.txt
- README.md
- AI_NOTLARI.md
- TEST_NOTLARI.md
- tests/test_api.py
- screenshots/
API'de tarif ekleme, listeleme, detay görüntüleme, güncelleme ve silme işlemleri bulunmalı.

Kodları BPR281 final proje şartnamesine uygun, anlaşılır ve çalıştırılabilir şekilde hazırla. Önce dosya yapısını oluştur, ardından her dosyanın kodlarını doldur. Henüz ekran görüntüsü veya sahte test sonucu oluşturma.
```

**Amaç:** Proje iskeletini ve temel REST API kapsamını tanımlamak.
**Yanıt özeti:** Flask/SQLite CRUD uygulaması, pytest testleri ve Türkçe
dokümantasyon oluşturuldu; sahte ekran görüntüsü/test sonucu eklenmedi.
**Karar ve gerekçe:** Uygulandı; dosyalar ve API kapsamı istekte açıkça
belirtildi. Test çıktıları yalnızca pytest gerçekten çalıştırıldıktan sonra
raporlandı.

### İstem 2 — JSON ana sayfası

**Tam metin:**

```text
Chefora REST API projemde tarayıcıdan ana adresi açtığımda 404 Kaynak bulunamadı hatası alıyorum.

app.py dosyasını kontrol et.

GET / endpointini ekle veya mevcut endpointi düzelt. Bu endpoint HTML değil, JSON yanıtı döndürmeli.

Yanıtta şunlar bulunsun:

- API adı: Chefora REST API
- Sürüm: 1.0.0
- API açıklaması
- GET, POST, PUT ve DELETE endpointlerinin listesi
Diğer endpointleri ve çalışan testleri bozma. Değişiklikten sonra pytest testlerini çalıştır ve sonucu bildir.
```

**Amaç:** Kök URL'den JSON API bilgisi sunmak.
**Yanıt özeti:** `GET /` için API adı, sürüm, açıklama ve endpoint listesini
döndüren JSON route eklendi; route testi yazıldı ve pytest çalıştırıldı.
**Karar ve gerekçe:** Uygulandı; HTML arayüzü eklemek yerine REST API kimlik
bilgileri JSON olarak döndürülerek istek karşılandı.

### İstem 3 — Tarif alanlarını modelle eşleme

**Tam metin:**

```text
Chefora projesinde POST /api/recipes isteği gönderdiğimde şu hata geliyor:

Desteklenmeyen alan(lar): category, name, preparation_time.

Lütfen app.py, db.py ve schema.sql dosyalarını birlikte incele. Tarif ekleme işleminde kullanılan alan adlarını ve doğrulama kurallarını karşılaştır.

API'nin tarif modeliyle tutarlı olmasını sağla. İstenen tarif alanları name, category, ingredients, instructions ve preparation_time olsun.

POST isteğinin başarılı olduğunda 201 Created ve JSON yanıtı döndürmesini sağla. PUT ve GET işlemlerini de bozma. Değişikliklerden sonra tüm pytest testlerini çalıştır ve sonucu bildir.
```

**Amaç:** API doğrulaması, INSERT/UPDATE sorguları ve SQLite şemasında aynı
tarif alanlarını kullanmak.
**Yanıt özeti:** Model alanları `name`, `category`, `ingredients`,
`instructions`, `preparation_time` olarak eşlendi; eski SQLite şemasını
koruyarak geçiren migration ve POST/GET/PUT testleri eklendi.
**Karar ve gerekçe:** Uygulandı; alan uyuşmazlığı doğrudan POST hatasına neden
oluyordu. Önceki tarifleri silmemek için geçiş sırasında kayıtlar korundu.

### İstem 4 — İsteğe bağlı `servings`

**Tam metin:**

```text
Chefora projesinde POST /api/recipes isteğinde şu hatayı alıyorum:

sqlite3.IntegrityError: NOT NULL constraint failed: recipes.servings

Lütfen app.py, db.py ve schema.sql dosyalarını incele. Tarif modelindeki alanlarla SQLite tablosunun ve INSERT sorgusunun alanları birbiriyle tutarlı olsun.

servings alanı tarif ekleme işleminde desteklensin. Kullanıcı bu alanı göndermezse varsayılan değer 1 olsun. POST isteği başarılı olduğunda 201 Created dönsün.

Mevcut veritabanı dosyası eski şemaya sahipse güvenli bir migration veya uyumlu güncelleme uygula. Mevcut tarifleri silme. GET, PUT ve DELETE işlemlerini bozma.

Son olarak tüm pytest testlerini çalıştır ve sonucu bildir.
```

**Amaç:** Servings değerini API ve veritabanı arasında desteklemek ve eski
veritabanlarıyla uyumluluğu sürdürmek.
**Yanıt özeti:** `servings` isteğe bağlı JSON alanı, doğrulaması ve SQLite
varsayılanı `1` olarak eklendi; eski kayıtları koruyan migration test edildi.
**Karar ve gerekçe:** Uygulandı; INSERT için açık varsayılan ve DB düzeyinde
varsayılan birlikte kullanılarak alan gönderilmediğindeki hata giderildi.

### İstem 5 — Git ignore kuralları

**Tam metin:**

```text
Chefora projesi için uygun bir .gitignore dosyası oluştur.

Şunları Git takibinin dışında bırak:

- **pycache**/
- *.pyc
- .pytest_cache/
- .venv/
- instance/*.sqlite3
- instance/*.db

Kaynak kodları, README dosyalarını, testleri ve screenshots klasöründeki beş PNG kanıtını hariç tutma.

Mevcut dosyaları silme. Ardından Git değişikliklerini kontrol et.
```

**Amaç:** Geçici Python/test dosyalarını ve yerel veritabanlarını Git dışı
bırakırken teslim dosyalarını korumak.
**Yanıt özeti:** Yalnızca belirtilen cache, sanal ortam ve veritabanı
desenlerini hariç tutan `.gitignore` eklendi; PNG dosyalarının hariç
tutulmadığı kontrol edildi.
**Karar ve gerekçe:** Uygulandı; ekran görüntülerine veya kaynak dosyalara
ignore kuralı eklenmedi ve var olan dosyalar silinmedi.

### İstem 6 — BPR281 T1–T10, arama ve dokümantasyon

**Tam metin:**

```text
Chefora projemi BPR281 resmi final proje şartnamesine tam uyumlu hâle getir.

Özellikle şu eksikleri düzelt:

1. GET /api/recipes endpointine büyük/küçük harfe duyarsız ?q= araması ekle.
2. Liste yanıtını şartnamedeki JSON array beklentisine uygun hâle getir.
3. T1–T10 test senaryolarının tamamını pytest ile doğrula. Eksik testleri ekle.
4. AI_NOTLARI.md dosyasına gerçekten kullanılan en az 5 promptun tam metnini, amaçlarını, yanıt özetlerini ve kabul/değişiklik gerekçelerini ekle. Gerçek konuşmalardaki promptları kullan; uydurma.
5. Bir route fonksiyonu ve bir doğrulama koşulu/SQL sorgusu için kendi sözlerimle açıklama yazılabilecek kod parçalarını hazırla.
6. TEST_NOTLARI.md dosyasını T1–T10 için girdi, beklenen sonuç, gerçekleşen sonuç ve geçti/kaldı sütunlarıyla düzenle.
7. README.md dosyasına GitHub repository bağlantısını ekle: [GITHUB_REPOSITORY_URL]
8. Mevcut çalışan CRUD işlemlerini ve beş ekran görüntüsünü koru.
Değişikliklerden sonra tüm testleri çalıştır. Gerçek sonuçları bildir ve henüz sahte test sonucu veya ekran görüntüsü oluşturma.
```

**Amaç:** Arama ve liste yanıtı davranışını şartname beklentisine yaklaştırmak,
T1–T10 testleri ile teslim dokümantasyonunu tamamlamak.
**Yanıt özeti:** Tarif adı üzerinde Türkçe büyük/küçük harf dönüşümlerini
destekleyen `q` filtresi ve JSON array liste yanıtı eklendi. T1–T10 pytest
senaryoları yazıldı; README'ye gerçek GitHub remote URL'si, bu dosyaya gerçek
konuşma promptları ve kod açıklaması için boş çalışma alanları eklendi.
Çalışan CRUD route'ları korunup beş PNG dosyasının varlığı kontrol edildi.
**Karar ve gerekçe:** İstenen davranışlar uygulandı. Depoda resmi BPR281
şartname belgesi bulunmadığından, resmi şartnameye tam uyum iddiası yapılmadı;
T1–T10 eşlemesi çalışma alanında test edilebilir mevcut API davranışlarına
göre dokümante edildi. Resmi test tanımları sağlanırsa isimlendirme/sonuçlar
onlara göre eşitlenmelidir.

## Kendi sözlerimle açıklama çalışması

Aşağıdaki gerçek route, tarifleri listeler ve varsa `q` aramasını uygular.
Önce kodu inceleyin; açıklama satırını kendi cümlelerinizle doldurun.

```python
@app.get("/api/recipes")
def list_recipes():
    rows = get_db().execute(
        "SELECT * FROM recipes ORDER BY id DESC"
    ).fetchall()
    recipes = [_serialize_recipe(row) for row in rows]
    query = _normalize_search_text(request.args.get("q", "").strip())
    if query:
        recipes = [
            recipe
            for recipe in recipes
            if query in _normalize_search_text(recipe["name"])
        ]
    return jsonify(recipes)
```

**Düzenlenebilir açıklama taslağı (AI önerisi; kendi sözlerim değildir):**

> Fonksiyon tarifleri veritabanından alıp JSON yanıtına uygun hâle getiriyor.
> İstek URL'sinde `q` değeri varsa bu değeri tarif adlarıyla büyük/küçük harf
> farkını dikkate almadan karşılaştırıp eşleşenleri bırakıyor. En sonunda
> sonuçları JSON dizisi olarak döndürüyor. Bu açıklamayı kendi anladığım
> şekilde yeniden yazacağım.

Aşağıdaki gerçek doğrulama koşulu `servings` alanını isteğe bağlı kabul eder,
ancak gönderilmişse pozitif tam sayı olmasını ister.

```python
servings = payload.get("servings", 1)
if isinstance(servings, bool) or not isinstance(servings, int) or servings < 1:
    return "servings en az 1 olan bir tam sayı olmalıdır."
```

**Düzenlenebilir açıklama taslağı (AI önerisi; kendi sözlerim değildir):**

> İstek içinde `servings` yoksa değer `1` kabul ediliyor. Alan gönderilmişse
> boolean olmayan bir tam sayı olması ve en az `1` olması gerekiyor; bu
> koşulları sağlamayan değerler doğrulamadan geçmiyor. Bunu kendi cümlelerimle
> yeniden açıklayacağım.

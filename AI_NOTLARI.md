# AI Kullanım Notları

Bu proje, kullanıcı tarafından belirtilen Chefora REST API kapsamı
doğrultusunda AI yardımıyla hazırlanmıştır. Uygulama Flask, SQLite ve pytest
kullanır; web arayüzü içermez.

## AI desteğinin kullanıldığı alanlar

- Flask uygulama fabrikası ve JSON tabanlı CRUD uç noktalarının oluşturulması
- SQLite bağlantı yönetimi ve tablo şemasının hazırlanması
- İstek doğrulama ve API hata yanıtlarının tutarlı hale getirilmesi
- CRUD ve hata durumlarını kapsayan pytest testlerinin hazırlanması
- Türkçe kurulum, kullanım ve test belgelerinin yazılması

## Doğrulama

Projeyi teslim etmeden önce `python -m pytest` komutunu çalıştırın ve
sonuçları kendiniz inceleyin. Bu not dosyası test çalıştırıldığına veya
herhangi bir test sonucuna dair iddia içermez.

## Gözden geçirme

Teslim öncesinde kodu ve BPR281 dersinin resmi proje şartnamesini karşılaştırın.
Özellikle beklenen alan adları, uç nokta biçimi, rapor/dokümantasyon gereksinimleri
ve teslim formatı ders sorumlusunun yayımladığı şartnameye göre doğrulanmalıdır.

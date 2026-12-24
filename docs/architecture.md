
# ContentFlow – Sistem Mimarisi

## 1. Genel Bakış

ContentFlow, dijital içeriklerin planlanması ve yönetilmesi için geliştirilmiş Flask tabanlı bir web uygulamasıdır. Kullanıcılar içerik ekleyebilir, mevcut içerikleri görüntüleyebilir, düzenleyebilir, silebilir ve yayın durumlarını takip edebilir.

## 2. Kullanılan Teknolojiler

- Python 3.11: Uygulama programlama dili.
- Flask: Web uygulaması çatısı.
- SQLite: Veritabanı yönetimi.
- HTML/CSS: Kullanıcı arayüzü.
- pytest: Otomatik test altyapısı.
- Git/GitHub: Sürüm kontrolü ve kaynak kod yönetimi.
- GitHub Actions: Sürekli entegrasyon.
- Docker: Uygulamanın container ortamında çalıştırılması.
- Render: Bulut üzerinde uygulama dağıtımı.

## 3. Mimari Bileşenler

### Kullanıcı Arayüzü
HTML şablonları ve CSS ile hazırlanmıştır. Kullanıcıların içerik işlemlerini gerçekleştirmesini sağlar.

### Uygulama Katmanı
Flask tarafından yönetilir. HTTP isteklerini karşılar ve içerik ekleme, listeleme, düzenleme, silme işlemlerini yürütür.

### Veri Katmanı
SQLite veritabanı kullanılır. İçerik kayıtları bu katmanda saklanır.

### Test Katmanı
pytest ile sağlık kontrolü ve içerik işlemlerine yönelik otomatik testler gerçekleştirilir.

### Dağıtım ve İzleme Katmanı
GitHub Actions otomatik testleri çalıştırır. Docker uygulamayı container içerisinde çalıştırır. Render bulut dağıtımını sağlar. Logging ve /health endpoint'i uygulamanın izlenmesine yardımcı olur.

## 4. Uygulama Akışı

1. Kullanıcı tarayıcı üzerinden uygulamaya erişir.
2. Flask gelen HTTP isteğini karşılar.
3. İlgili işlem gerçekleştirilir.
4. Gerekli veriler SQLite üzerinden okunur veya güncellenir.
5. Sonuç HTML sayfası olarak kullanıcıya gösterilir.

## 5. CI/CD Süreci

Kod GitHub deposuna gönderildiğinde GitHub Actions workflow'u otomatik testleri çalıştırır. Render üzerinde On Commit otomatik dağıtım ayarı sayesinde main branch değişiklikleri dağıtım sürecini başlatır.

## 6. Bulut Dağıtımı

Uygulama Docker altyapısı kullanılarak Render platformunda yayımlanmıştır.

Canlı adres: https://contentflow-p8af.onrender.com

Sağlık kontrolü: https://contentflow-p8af.onrender.com/health

## 7. Sınırlamalar

Render ücretsiz hizmetinde uygulama bir süre kullanılmadığında uyku moduna geçebilir. SQLite verileri kalıcı disk yapılandırılmadığı için yeniden başlatma veya dağıtım sonrasında korunmayabilir.

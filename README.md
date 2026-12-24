
# ContentFlow – Dijital İçerik Yayın Takvimi

ContentFlow, dijital içeriklerin planlanmasını ve yönetilmesini kolaylaştırmak amacıyla geliştirilmiş web tabanlı bir içerik yayın takvimi uygulamasıdır.

## Proje Özellikleri

- Yeni içerik ekleme
- İçerikleri listeleme
- İçerikleri düzenleme ve silme
- İçeriklerin yayın durumlarını takip etme
- Sağlık kontrolü (Health Check)
- Uygulama loglama

## Kullanılan Teknolojiler

- Python 3.11
- Flask
- SQLite
- HTML ve CSS
- pytest
- Git ve GitHub
- GitHub Actions
- Docker
- Render

## Kurulum

Depoyu bilgisayarınıza klonlayın:

```bash
git clone https://github.com/gulsemulusoy/ContentFlow.git
cd ContentFlow
```

Sanal ortam oluşturun:

```bash
python -m venv venv
```

Sanal ortamı etkinleştirin (Windows):

```powershell
venv\Scripts\activate
```

Gerekli paketleri yükleyin:

```bash
pip install -r requirements.txt
```

## Uygulamayı Çalıştırma

```bash
python app.py
```

Tarayıcıdan aşağıdaki adresi açın:

http://127.0.0.1:5000

## Otomatik Testler

Testleri çalıştırmak için:

```bash
python -m pytest -v
```

Projedeki testler sağlık kontrolü, içerik ekleme, düzenleme ve silme işlemlerini kontrol eder.

## Docker

Docker imajı oluşturmak için:

```bash
docker build -t contentflow .
```

Container başlatmak için:

```bash
docker run -d --name contentflow-container -p 5000:5000 contentflow
```

## Health Check

Uygulamanın sağlık kontrolü adresi:

http://127.0.0.1:5000/health

## Canlı Uygulama

https://contentflow-p8af.onrender.com

## GitHub Deposu

https://github.com/gulsemulusoy/ContentFlow

## CI/CD

GitHub Actions kullanılarak otomatik test süreci yapılandırılmıştır. Render üzerinde otomatik dağıtım etkinleştirilmiştir.

## Veritabanı

Uygulama verileri SQLite veritabanında saklanmaktadır.

**Not:** Render ücretsiz hizmetinde servis yeniden başlatıldığında veya yeniden dağıtıldığında yerel SQLite verileri kalıcı olmayabilir.

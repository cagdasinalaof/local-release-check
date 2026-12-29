# Local Release Check — Türkçe

> Belgeler v0.1.1 ile uyumludur; komut satırı çıktısı İngilizcedir, henüz çevrilmemiştir.

### Amaç
Yayın dosyasını GitHub'a yüklemeden önce yerel derleme, test, paketleme ve bütünlük doğrulamasını tek akışta tamamlamak; gereksiz bulut CI çalıştırmalarını azaltmak. Python standart kütüphanesi dışında çalışma zamanı bağımlılığı yoktur.

- Açıkça güvenilen yerel derleme ve test komutlarını çalıştırır; hata varsa durur.
- Dağıtıma ayrılmış klasörden ZIP ve SHA-256 dosya manifesti oluşturur.
- Arşivi çıkarmadan eksik, fazla, değiştirilmiş, çakışan ve güvensiz dosya yollarını denetler.
- JSON doğrulama sonucu ve arşiv özeti verir.

```sh
python3 releasecheck.py release example-steps.json staging dist/my-app.zip --trust-config
python3 releasecheck.py verify dist/my-app.zip
python3 -m unittest discover -s tests -v
```

Örnek komutları kendi projenize uyarlayın; yalnız inceleyip güvendiğiniz yapılandırmaları çalıştırın. Dağıtım klasöründe sadece paylaşılması uygun dosyalar bulunmalıdır. Windows'ta `py -3` veya `python` kullanılabilir. Araç, zararlı yazılım/gizli bilgi tarayıcısı ya da dijital imza değildir. Manifest tek başına yayıncının kimliğini kanıtlamaz; arşiv özetini güvenilir ayrı bir kanaldan paylaşın. Erken aşamadaki bu sürüm Linux ve Windows yerel testleri geçti; macOS doğrulaması bekliyor.

[Hızlı başlangıç](quickstart.md) · [Gerçek test kaydı](demo-transcript.md) · [İndir](https://github.com/cagdasinalaof/local-release-check/releases) · [English README](../README.md)

**v0.1.1:** Linux 27/27; Windows 26 başarılı, POSIX izin testi atlandı; macOS test edilmedi. Bozuk ZIP ve JSON hata yönetimi iyileştirildi. Wheel çevrimdışı kurulabilir. Haricen güvenilir SHA-256 ile doğrulama ve sıkıştırmasız ZIP seçeneği eklendi.

[Verification record / Test evidence](v011-test-evidence.md)

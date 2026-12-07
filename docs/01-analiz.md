# 1. Kurulum ve referans analizi

Python ve FFmpeg sürümlerini `python --version` ve `ffmpeg -version` ile doğrula. Node.js ve Git de önerilir. Windows'ta Python komutu `py` olabilir. Kaynakları resmi sitelerden kur.

Codex:
```sh
codex plugin marketplace add JuneYaooo/rea-video
codex plugin add rea-video@rea-video
```
Claude Code:
```sh
claude plugin marketplace add JuneYaooo/rea-video
claude plugin install rea-video@rea-video
```
Antigravity:
```sh
npx skills add JuneYaooo/rea-video -g -a antigravity -y
```
Komutlar upstream README'den alınmıştır; çalıştırmadan önce sürümleri ve üçüncü taraf kodu kontrol et. Ajanın kurulum yapmasını isteyebilirsin; gereksiz sistem erişimi verme.

İzinli iki veya üç MP4 dosyasını `references/` klasörüne koy. Ajan talimatı: Her videoyu rea-video ile ayrı analiz et, raporları ve VIDEO.md dosyalarını sakla. Belirsiz çekimleri karelerle kontrol et. Kamera, kesme, altyazı, müzik, anlatıcı, ritim ve sahne türü konusunda gözlem ile çıkarımı ayır. Her videoda ortak olan özelliklerden templates/STIL.md dosyasını doldur. Konu, özgün karakter ve sesleri kopyalama.

rea-video analiz eder; kendisi 3D render motoru değildir. Sıkıştırılmış videolarda sınıflandırma hatalı olabilir. Harici görsel model isteğe bağlı ve ücretli olabilir. Ham referansları GitHub'a yükleme.

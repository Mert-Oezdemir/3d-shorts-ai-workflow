# Kodla 3D Shorts üretimi — Türkçe açık kaynak rehber

Referans videolardan genel anlatım tekniklerini öğren, özgün senaryo ve animasyon üret, yerelde MP4 render al. Blender arayüzü bilmek şart değildir. Bu proje rea-video'nun resmi dağıtımı değildir.

## Başlangıç

1. Python 3.10+, FFmpeg, Git ve (Three.js için) Node.js kur.
2. [Kurulum ve analiz](docs/01-analiz.md) adımlarını uygula.
3. [STIL.md](templates/STIL.md) ve [üretim görevi](templates/URETIM.md) dosyalarını doldur.
4. [Üretim ve ses](docs/02-uretim.md) ile özgün sahneler oluştur.
5. Ücretsiz, yerel örneği çalıştır:

```sh
python -m pip install -r requirements.txt
python example/render.py --output demo.mp4
```

Örnek, basitleştirilmiş perspektifli dişli animasyonudur; gerçek Three.js renderı değildir. Ses yoktur. FFmpeg PATH üzerinde bulunmalıdır.

## Kaynaklar

[Kaynak ve araç dizini](docs/03-kaynaklar.md) • [Kalite, maliyet ve haklar](docs/04-kalite.md)

## Üretim akışı

Referans MP4 → rea-video → VIDEO.md → ajan görsel kontrolü → STIL.md → özgün metin → ses ve zamanlama → storyboard → Three.js/Blender/Remotion → render → FFmpeg → kalite kontrolü.

## Durum

Yerel örnek bir başlangıç prototipidir. Referans analizi, ücretli servisler, Three.js ve uçtan uca kanal üretimi kullanıcı ortamında ayrıca doğrulanmalıdır. İzlenme ve gelir garantisi yoktur.

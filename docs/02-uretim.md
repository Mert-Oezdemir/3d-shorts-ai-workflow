# 2. Üretim

Önce özgün konu ve doğrulanmış kaynaklar seç. İlk 1–2 saniyede merak uyandır, sonra kısa bir açıklama ve sonuç oluştur. Konuşmalı formatta metni seslendir, süreyi gerçek ses dosyasından ölç; konuşmasız formatta ritim ve görsel açıklamayı planla.

- Three.js: geometriler, ışıklar, kamera ve zamana bağlı animasyon. Playwright ile sabit zaman adımlarında PNG kareleri yakala; fiziksel süreyi kare numarasından hesapla. 3D varlıkları lisanslı kaynaklardan al.
- Blender: Python betiğiyle daha gelişmiş fizik, rig ve ışık; arayüz kullanımı zorunlu değil.
- Remotion: React bileşenlerinden hareketli grafikler, altyazı ve kompozisyon. Ticari lisans şartlarını kontrol et.
- 2.5D: özgün görselleri katmanlara ayır; alfa kanalı veya chroma key ile arka plan ve ön planı ayrı hareket ettir. Mimik ve gerçek 3D hareket bekleme.
- Ses: kendi sesin, lisanslı yerel TTS veya Kie gibi API. API anahtarını .env içinde tut, hiçbir zaman commit etme. Ücretli çağrı öncesi bütçe onayı al. Model ve fiyatı sağlayıcıdan doğrula.
- Zamanlama: sağlayıcının kelime zamanlarını veya Whisper tabanlı transkripsiyonu kullan; altyazıyı elle kontrol et.

PNG dizisinden sesli MP4:
```sh
ffmpeg -framerate 30 -i frames/%06d.png -i narration.wav -c:v libx264 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart shorts.mp4
```
Kareleri 000000.png'den başlat; ses ve kare sürelerini önceden eşitle. 1080x1920, 30 fps hedefle. Sessiz video için ikinci giriş ve ses seçeneklerini çıkar. Seslendirme sonrasında müzik ve efektleri ayrı izlerde miksle; konuşma anlaşılır kalsın.

`ffprobe -v error -show_streams -show_format shorts.mp4` ile teknik kontrol yap. Videoyu baştan sona izle, altyazı ve fizik doğruluğunu kontrol et. Yeni konular için stil dosyası ve sahne bileşenlerini tekrar kullan, hikâyeleri özgün tut.

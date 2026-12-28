---
type: concept
title: Siyaset Bilimi Metodolojisi
description: 'Siyaset biliminde kullanılan araştırma yöntemleri ve metodolojik yaklaşımlar. Karşılaştırmalı siyaset, anket araştırmaları, çok düzeyli modeller, deneysel yöntemler.'
tags:
- akademik
- metodoloji
timestamp: '2026-07-24T11:00:00Z'
created: 2026-07-24
updated: 2026-09-27
confidence: medium
---
# Siyaset Bilimi Metodolojisi

Siyaset bilimi araştırmalarında kullanılan başlıca yöntemler:

- **Karşılaştırmalı siyaset:** Ülkeler arası karşılaştırmalı analiz
- **Çok düzeyli modeller:** Bireysel ve bağlamsal faktörlerin bir arada analizi
- **Anket araştırmaları:** Feeling thermometer, sosyal mesafe ölçekleri
- **Deneysel yöntemler:** Anket deneyleri, saha deneyleri
- **Boylamsal analiz:** Panel veri, zaman serisi
- **Metin analizi:** İçerik analizi, söylem analizi; LLM/metin madenciliği: ince ayarlı transformer sınıflandırıcıları (DeBERTa) + gpt-5.2 çapraz doğrulaması
- **Vaka içi nedensel çıkarım:** Süreç takibi (process tracing), kritik kavşak çözümlemesi

İlgili kavramlar: [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma]], [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma]], [[concepts/surec-takibi-ve-nedensel-mekanizma.md|Süreç Takibi ve Nedensel Mekanizma]]

## Kane (2025): anlamsız sonuçların yedi alternatif açıklaması (anket deneyi)

**ITT** anlamsız çıktığında "etki yok" demeden önce yedi **alternatif açıklama (AE)** elenmeli (Kane 2025, *JEPS* 12(1):110–125, DOI `10.1017/XPS.2024.1`):

1. **Katılımcı dikkatsizliği** — ITT'yi sıfıra yanlılar; tahmini oranlar %15–40. Talimat/olgusal manipülasyon kontrolü; tedavi sonrası dikkat ölçütüyle katılımcı atmak rastgele atamayı bozar (tedavi öncesi dikkat ölçütü kullan).
2. **Manipülasyon başarısızlığı** — bağımsız değişken gerçekten değişmiyor; klasik manipülasyon kontrolü şart (siyaset bilimi deneylerinin <%50'sinde var).
3. **Ön-tedavi (pre-treatment)** — katılımcılar bilgiyi deneyden önce almış; tedavi öncesi maruziyet ölçütü + daha güçlü stimulus.
4. **Yetersiz güç** — en küçük anlamlı etki varsayımıyla güç analizi; bloklama, koşul azaltma, kovaryat düzeltmesi.
5. **Y'nin kötü ölçümü** — çoklu gösterge + toplam skor.
6. **Tavan/taban etkileri** — kontrol ortalamalarına bak; Tobit; daha az kaba ölçekler.
7. **Karşıt yönlü etkiler** — alt gruplarda ters etki; tedavi/kontrol Y varyans karşılaştırması (Coppock vd. 2020).

**Kontrol listesi (Tablo 1):** herhangi bir AE'ye "Hayır" → anlamsız ITT yanlış hipotezden değil AE'den olabilir; tümüne "Evet" → "etki yok" kanıtı güçlenir. Detay: [[raw/articles/2025-03-01_more-than-meets-the-itt-a-guide-for-anticipating-a.md]]

## İlgili Makaleler
- [[raw/articles/2025-03-01_more-than-meets-the-itt-a-guide-for-anticipating-a.md|Kane (2025) — More than meets the ITT (JEPS)]]
- [[raw/articles/2026-09-23_listening-to-leaders-illiberal-speech-as-a-symptom.md|Listening to Leaders: Illiberal Speech as a Symptom of Democratic Decline]] — ISI: DeBERTa ince ayarı, insan kodlayıcı altın standardı, Bayesçi dinamik latent değişken modeli (ölçüm + doğrulama akışı).
- [[raw/articles/2025-11-24_forecasting-social-science-evidence-from-100-proje.md|Forecasting Social Science: Evidence from 100 Projects]] — 100 proje, 53.298 tahmin: araştırma sonuçlarını önceden tahmin etme, güç hesabı ve büzüştürülmüş topluluk tahmini.
- [[raw/articles/2026-08-31_autoethnography-understandings-evolution-and-the-i.md|Christou (TQR 2026) — GenAI otoetnografik yöntemi nasıl bozuyor]]

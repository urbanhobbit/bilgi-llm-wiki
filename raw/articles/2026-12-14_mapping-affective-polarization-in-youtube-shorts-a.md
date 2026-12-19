---
type: raw_article
title: 'Mapping Affective Polarization in YouTube Shorts: A Data-Driven Analysis of
  Political Communication During the 2023–2024 Israel–Hamas War'
description: 'Daniel Miehling (Indiana University Bloomington) — **"Mapping Affective
  Polarization in YouTube Shorts: A Data-Driven Analysis of Political Communication
  During the 2023–2024 Israel–Hamas War"**, *Dig...'
resource: https://arxiv.org/abs/2612.22007
tags:
- akademik
- medium
timestamp: '2026-12-19T01:56:35Z'
source_file: 2026-12-18_user-links-adhoc-3.json
category: AKADEMİK ÖZEL
priority: medium
roles:
- method
published: '2026-12-14'
---

# Mapping Affective Polarization in YouTube Shorts: A Data-Driven Analysis of Political Communication During the 2023–2024 Israel–Hamas War

**Author(s):** Daniel Miehling (Indiana University Bloomington)

**Published:** 2026-12-14

**Source:** [https://arxiv.org/abs/2612.22007](https://arxiv.org/abs/2612.22007)

## Summary

Daniel Miehling (Indiana University Bloomington) — **"Mapping Affective Polarization in YouTube Shorts: A Data-Driven Analysis of Political Communication During the 2023–2024 Israel–Hamas War"**, *Digital Hate Review*, 2026, DOI `10.66144/gs3a404`, arXiv `2612.22007` (14 Ara 2026, 19 s.). **Veri:** resmî YouTube API'siyle toplanan, **4 devlet destekli haber kanalının** (Al Jazeera English, BBC News, Deutsche Welle, TRT World) Şubat 2024'te başlayan yakalama ile bir yıl boyunca yayınladığı **2.370 Shorts** altındaki **3,4 milyon+ yorum/yanıt** (787.000 farklı kullanıcı). Toplama 7 Ekim 2023'ten iki hafta sonra başlıyor; olay öncesi taban çizgisi (baseline) yok. **Yöntem:** ABSA (aspect-based sentiment analysis) — DeBERTa-v3-large-absa-v1.1 ince ayar (PyABSA, A100, 5 epoch) → bağımlılık ayrıştırmasıyla cümle–aspect çiftleri; 7 aspect: Israel, Palestine, Palestinians, Hamas, Jews, Muslims, Zionists. İnsan etiketlemesi: 5.147 segment, 7 terim; güvenilirlik **κ = 0,86**, **α = 0,85** (500 segmentlik tabakalı alt örneklem); model **Accuracy 0,78 / macro-F1 0,78**; negatif sınıf F1 0,79, nötr 0,75, pozitif 0,81. **Bulgular (yorumlarda duygu dağılımı, %):** **Hamas** tüm kanallarda %63–73 negatif (poz. %2,5–3,4); **Israel** AJ %56 / TRT %49 negatif, BBC ve DW ~%51 negatif ama **%13–14 pozitif**; **Zionists** %88,6–90,0 negatif; **Palestine** TRT'de **%66,7 pozitif** (AJ %64,7, DW %46,5, BBC %38,6); **Palestinians** %25–40 pozitif; **Muslims** çoğunlukla nötr (AJ'de %66,7 negatif, TRT'de %26,9 pozitif); **Jews** çoğunlukla nötr, DW'de %100 nötr. **Yazarın çerçevesi:** 'duygusal kutuplaşma, devlet destekli medya söylemine tepki olarak oluşuyor' — yani yorumlardaki duygu örüntüsünün kanalın yayın hattına (AJ/TRT vs BBC/DW) bağlı olduğunu iddia ediyor. Nitel okuma: 'soykırım' Israel için suçlayıcı, Palestine için mağduriyet çerçevesi olarak kullanılıyor; 'Zionists' ve 'Jews' ayrımı (Holokost sonrası suçluluk manipülasyonu, 'victim reversal', kodlu dil). **Sınırlar (yazar):** yalnız yorum içeriğine bakıyor, kullanıcı/hesap özellikleri yok; video görüntüsü analiz edilmiyor; sınıf dengesizliği (Zionists/Hamas için pozitif örnek neredeyse yok); sentetik veri yok; veri paylaşılamıyor (YouTube API kısıtı); yorumların önemli kısmı silinmiş/erişilemez. **Eleştirel not (kanıt boşluğu):** 'tepki olarak oluşuyor' nedensel dil; tasarım kesitsel/gözlemsel bir duygu-madenciliği — kanalın söylemi ile yorum duygusu arasında korelasyon dışı bir mekanizma test edilmiyor, olay öncesi taban çizgisi yok. Ayrıca aspect listesinde 'Hamas' ile 'Palestinians' ayrımı operasyonel tanıma bağlı. Tek yazarlı; hakemli dergi olarak *Digital Hate Review*'da yayınlanmış (arXiv sürümüyle birlikte). 

## Key Points

- Daniel Miehling (Indiana University Bloomington), 'Mapping Affective Polarization in YouTube Shorts', Digital Hate Review 2026, DOI 10.66144/gs3a404, arXiv:2612.22007 (19 s., 14 Ara 2026).
- Veri: 4 devlet destekli kanal (Al Jazeera English, BBC News, Deutsche Welle, TRT World) × 2.370 Shorts → 3,4 milyon+ yorum/yanıt, 787.000 kullanıcı; YouTube API; 7 Ekim 2023'ten iki hafta sonra başlıyor, olay öncesi taban çizgisi yok.
- Yöntem: DeBERTa-v3-large-absa-v1.1 → 7 aspect (Israel, Palestine, Palestinians, Hamas, Jews, Muslims, Zionists); insan etiketi 5.147 segment, κ=.86, α=.85; Accuracy .78, macro-F1 .78.
- Sonuçlar: Hamas %63–73 negatif; Israel AJ %56 / TRT %49 negatif, BBC-DW %13–14 pozitif; Zionists %88,6–90 negatif; Palestine TRT %66,7 pozitif (AJ 64,7, DW 46,5, BBC 38,6); Muslims çoğunlukla nötr; Jews nötr (DW %100).
- Yazarın iddiası: 'duygusal kutuplaşma devlet destekli medya söylemine tepki olarak oluşuyor' — ancak tasarım gözlemsel, nedensel mekanizma test edilmiyor.
- Nitel bulgu: 'soykırım' Israel için suçlayıcı, Palestine için mağduriyet çerçevesi; 'Zionists' ile 'Jews' ayrımı; 'victim reversal' ve kodlu dil.
- Sınırlar: yalnız yorum içeriği (kullanıcı özelliği yok), video görüntüsü analiz edilmiyor, sınıf dengesizliği, veri paylaşılamıyor, silinen yorumlar.
- Kanıt zinciri: X/gateway raporu → opentrain.ai özet sayfası → arXiv abs + PDF (19 s., 60.611 karakter pdftotext) doğrudan indirildi.

## Turkey Context

Türkiye için iki açıdan önemli: (1) **TRT World** dört kanaldan biri ve **Palestine için pozitiflikte en yüksek** (%66,7) — 'devlet destekli yayıncılık yorum duygusunu biçimlendiriyor' argümanı Türkiye örneğinden geçiyor; (2) **7 Ekim sonrası Türkiye'de İsrail–Filistin söylemi** ve sosyal medya kutuplaşması üzerine çalışanlar için hazır bir yöntem (ABSA + bağımlılık ayrıştırması) ve karşılaştırmalı kanal ölçümü. ⚠️ Bununla birlikte: çalışma Türkçe içerik içermiyor (kanallar İngilizce), tek yazar ve nedensel iddia için tasarım yetersiz; 'affective polarization' kavramı burada klasik anlamda (partizanlar arası düşmanlık) değil, **ölçüm/gösterge** düzeyinde kullanılıyor. TRT World iddiası 'kanal yayını → yorum duygusu' biçiminden 'yorumcuların kitlesi ve seçici izleme etkisi' biçimine de okunabilir.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/affective-polarisation.md|Affective Polarisation]]
- [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma (Affective Polarization)]]
- [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma ve Dijital Platformlar]]
- [[concepts/aspect-tabanli-duygu-analizi.md|Yön-Özellikli Duygu Analizi (ABSA)]]
- [[concepts/metin-madenciligi.md|Metin Madenciliği]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/daniel-miehling.md|Daniel Miehling]]
- [[entities/arxiv-org.md|Arxiv Org]]

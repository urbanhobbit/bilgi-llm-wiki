---
type: concept
title: 'Toplam Simüle Edilmiş Anket Hatası (TS²E — Total Simulated Survey Error)'
description: 'Anket metodolojisindeki Total Survey Error çerçevesinin LLM tabanlı anket simülasyonlarına uyarlanması: hataları saha öncesi, saha ve saha sonrası aşamalara yerleştirir; ayrıca LLM anketlerini insan verisiyle kıyaslarken ortaya çıkan üç değerlendirme safsatasını adlandırır.'
tags:
- kavram
- metodoloji
- anket-yontemi
- yapay-zeka
- olcum
timestamp: '2026-12-13T12:15:00Z'
created: 2026-12-13
updated: 2026-12-13
sources:
- raw/articles/2026-11-16_total-simulated-survey-error-designing-and-diagnos.md
related:
- sentetik-populasyonlar
- sentetik-odak-gruplari
- sentetik-agentlarin-psikometrik-gecerliligi
- olcum-araclari
confidence: medium
---

# Toplam Simüle Edilmiş Anket Hatası (TS²E)

## Neden gerekli

LLM'ler "silicon sample" olarak anket yanıtı ürettiğinde, kalite tartışması genellikle tek bir soruya sıkışıyor: *"insan verisine ne kadar benziyor?"* Bu soru üç şeyi gizliyor: (a) **hangi** insan verisine benzediğini, (b) benzerliğin **hangi tasarım kararları** altında ölçüldüğünü, (c) karşılaştırmanın kendisinin **hangi hataları** taşıdığını.

TS²E çerçevesi (Sen vd., 2026) bu boşluğu, klasik **Total Survey Error** (Groves & Lyberg) mantığını LLM simülasyonuna taşıyarak dolduruyor: hata, yaşam döngüsünün **her aşamasında** doğar ve aşamalar birbirine bağımlıdır.

## Dokuz hata bileşeni, üç aşama

| Aşama | Hata bileşeni | Ne demek |
|---|---|---|
| **1. Saha öncesi** | Specification | Ölçülmek istenen kavram yanlış tanımlanmış (yapı geçerliliği) |
| | Representation | Hedef popülasyon ile simülasyon birimleri örtüşmüyor |
| | Persona construction | Persona seçimi, öznitelik seçimi ve metne dökme kararları |
| **2. Saha** | Sampling | Hangi birimlerin simüle edileceğinin seçimi |
| | Articulation | Aynı kavramın farklı soru ifadeleriyle farklı yanıt üretmesi |
| | Response generation | Modelin kendi eğilimleri, eğitim verisi kirlenmesi |
| | Hidden measurement | Modelin ölçtüğü şeyin, iddia edilen kavram olmaması |
| **3. Saha sonrası** | Response processing | Serbest metni oya çevirme (regex, LLM yargıcı, JSON) |
| | Adjustment | Ağırlıklandırma, kalibrasyon, düzeltme |

Kavramsal olarak en faydalı ayrım: **digital twins** (birey düzeyi persona — bir ANES katılımcısını taklit etmek) ile **digital populations** (grup düzeyi persona — "sen bir Demokrat'sın") arasındaki fark. İkisi farklı hata profili üretiyor.

## Üç değerlendirme safsatası

1. **Ground Truth Fallacy** — İnsan anketini "altın standart" saymak. Oysa anket verisinin kendisi de TSE taşır; üstelik **eğitim verisi kirlenmesi** (modelin taklit etmesi gereken yanıtları zaten görmüş olması, ya da "insan" verisinin kısmen LLM'le üretilmiş olması) performansı yapay olarak şişirir.
2. **Single Best Metric Fallacy** — Tek metrikle karar vermek. Birey düzeyi (F1, κ) ve dağılım düzeyi (TVD, Wasserstein) metrikleri **farklı konfigürasyonları en iyi ilan edebilir**.
3. **Context Drift Fallacy** — Simülasyonun kurulduğu bağlamdan farklı bağlama genellenmesi.

## Ampirik kanıt (2024 ABD seçimi)

288 konfigürasyonlu multiverse analizi (ANES referans, 5.071 katılımcı):

| Gösterge | Değer |
|---|---|
| Ortalama ağırlıklı F1 | **0.605** (±0.14) |
| En iyi konfigürasyon | **F1 0.827 / TVD 0.060** |
| En kötü konfigürasyon | **F1 0.338 / TVD 0.506** |
| F1–TVD sıralama korelasyonu | ρ = **−0.86** (p<0.001) — ama "en iyi" konfigürasyon metriğe göre değişiyor |
| Alt grup F1 | liberaller 0.75 · aşırı liberaller 0.71 · hafif liberaller 0.66 · **ortalama 0.60** · ılımlılar daha düşük |

**Yorum:** Aynı veri, aynı modeller — sadece tasarım kararları değişince performans **0.34 ile 0.83 arasında** salınıyor. Bu, "LLM seçmeni şöyle düşünüyor" tipi bulguların, raporlanmayan tasarım kararlarının artefaktı olabileceğini gösteriyor.

## Kullanım

Bu çerçeve bir **raporlama standardı** olarak kullanılmalı: bir simülasyon çalışması yayınlanırken dokuz bileşenin her biri için hangi kararın alındığı ve hangi hatanın kabul edildiği yazılmalı. Makalenin Ek 9.4'ü bunun için kontrol listesi veriyor.

## Sınırlar

- Çerçeve **tanısal**, düzeltici değil: hataları adlandırıyor, giderme yöntemi sunmuyor.
- Ampirik kanıt tek ülke (ABD), tek seçim, tek referans anket (ANES). Başka bağlamlarda hata büyüklükleri farklı olabilir.
- Türkiye gibi yüksek kaliteli referans panel verisinin bulunmadığı yerlerde "ground truth" ayağı kurulamıyor — çerçevenin kendisi kullanılsa bile karşılaştırma temeli zayıf kalır.

Bkz. [[concepts/sentetik-populasyonlar.md|Sentetik Popülasyonlar]], [[concepts/sentetik-agentlarin-psikometrik-gecerliligi.md|Sentetik Agentların Psikometrik Geçerliliği]].

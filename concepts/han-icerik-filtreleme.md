---
type: concept
title: 'HAN İçerik Filtreleme (High-Arousal Negative Content)'
description: 'Sosyal medya akışından öfke, korku ve infial içeren gönderileri kullanıcı tarafında gizleyen müdahale. İyi oluşu artırıyor, etkileşimi artırmıyor; etkisi duygusal yoğun dönemlerde büyüyor.'
tags:
- kavram
- sosyal-medya
- duygu
- mudahale
- deneysel-tasarim
timestamp: '2026-12-14T04:25:00Z'
created: 2026-12-14
updated: 2026-12-14
sources:
- raw/articles/2026-09-15_reducing-negative-sentiment-on-social-media-increa.md
related:
- duygusal-kutuplasma
- sosyal-kutuplasma
- yapay-zeka-yonetisimi
confidence: medium
---

# HAN İçerik Filtreleme

## Tanım

**HAN (High-Arousal Negative)**: yüksek uyarılmalı olumsuz duygusal içerik — öfke, korku, infial (outrage). "Rage bait" olarak bilinen içerik türünün duygusal çekirdeği: sadece olumsuz değil, **harekete geçirici** olması." Olumsuz ama düşük uyarılmalı içerik (üzüntü, kaygılı haber) tanım dışı.

## Müdahale nasıl çalışıyor

[[raw/articles/2026-09-15_reducing-negative-sentiment-on-social-media-increa.md|Schöne vd. (arXiv 2026)]] sosyal medya platformlarından bağımsız, **istemci tarafında** çalışan bir tarayıcı eklentisi kuruyor:

- Her gönderiyi gerçek zamanlı puanlıyor (**SentiStrength**, sözlük tabanlı)
- HAN eşiğini aşan gönderileri gizliyor
- Platform API'si, algoritması veya şirket izni **gerekmiyor**

Bu tasarımın siyasi önemi: platformun kendi feed'ini değiştirmesini beklemeden yapılabilecek bir müdahale olduğunun kanıtı.

## Bulgular (3 saha deneyi)

| | Study 1 (öncesi) | Study 2 (seçim haftası) | Study 3 (sonrası) |
|---|---|---|---|
| N | 97 | 92 | 217 |
| Yaşam tatmini | **β=0.032** (p=.004) | **β=0.055** (p=.004) | **β=0.027** (p=.025) |
| Duygusal deneyim | anlamsız | **β=0.089** (p=.02) | anlamsız |
| Depresyon | anlamsız | **β=−0.12** (p=.004) | anlamsız |
| Anksiyete | anlamsız | **β=−0.13** (p<.001) | anlamsız |

Toplam **N=406, 9.795 gözlem**; her katılımcı bir hafta filtreli, üç hafta filtresiz akış görüyor.

**Etki, duygusal yoğun dönemde büyüyor** — seçim haftasında ruh sağlığı belirtileri de düşüyor. Kalıcılık yok: filtre kapanınca etki kayboluyor.

## Etkileşim maliyeti yok

| Metrik | Sonuç |
|---|---|
| Geçirilen süre | değişmiyor (b=−0.31, p=.70) |
| Görüntülenen gönderi | **−%11** (b=−0.13, p<.001) |
| Beğeni | anlamsız |
| Paylaşım | hafif azalma |

Platformların "kullanıcıyı kaybederiz" gerekçesi bu veriyle zayıflıyor: iyi oluş artıyor, ekran süresi aynı kalıyor.

## Yöntemsel uyarılar

- **Ölçüm aracı zayıf:** SentiStrength doğruluğu %59 (olumlu) / %66 (olumsuz). Bu, gerçek etkiyi **hafife alır** (attenuation) — yani etki daha büyük olabilir; ama aynı zamanda **neyin** filtrelendiğini belirsizleştirir.
- **Ön kayıt:** Study 2-3 ön kayıtlı, ancak ön kayıttaki **üç birincil hipotezden** yalnızca biri (H3) bu makalede raporlanıyor; diğer ikisi duygu normlarıyla ilgili ve ayrı bir yayının konusu olabilir.
- **Örneklem:** ABD'li yetişkinler, tek platform (X), tek seçim döngüsü.

## Türkiye notu

Teknik olarak tekrarlanabilir (istemci tarafı eklenti), ama **Türkçe için HAN sözlüğü yok** — SentiStrength İngilizce. Türkiye'de bu çalışma önce Türkçe duygu sözlüğü geliştirmeyi gerektirir; bu kendi başına bir araştırma programı. Buna karşılık seçim döneminde etkinin büyümesi, Türkiye'nin kampanya haftaları için doğrudan test edilebilir bir hipotez.

Bkz. [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma]], [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma]], [[entities/stanford-university.md|Stanford University]].

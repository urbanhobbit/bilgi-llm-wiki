---
type: concept
title: "Öneri Algoritmaları ve Ağ Parçalanması (Adaptive Voter Modeli)"
description: "Veider vd. (2026): sosyal ve yapısal-benzerlik önerileri ağı küçük yankı odalarına parçalıyor; rastgele bağ iki bileşene keskin geçiş yapıyor."
tags:
- kavram
- kutuplasma
- oneri-algoritmasi
- yanki-odasi
- ag-bilimi
- adaptive-voter-model
timestamp: '2026-12-31T04:40:00Z'
created: 2026-12-31
updated: 2026-12-31
sources:
- raw/articles/2026-12-21_social-media-recommendation-algorithms-shape-polar.md
related:
- cok-boyutlu-friedkin-johnsen-ve-konu-baglantisi
- filtre-baloncuklari
confidence: medium
---
# Öneri Algoritmaları ve Ağ Parçalanması

**Kaynak:** Veider, Jäger & Tang (2026), arXiv:2601.14319v2 — ön-baskı.

## Model

Uyarlanabilir voter modeli; öneri tipleri **bağ yeniden-düzenleme** kuralı: sosyal (`p_l`, arkadaşın arkadaşı), yapısal benzerlik (`p_c`, ortak komşu), rastgele (`p_g`). ER / WS / BA ağları.

## Bulgu

- Sosyal ve yapısal-benzerlik **küçük yankı odalarına** parçalıyor; rastgele **iki bileşene** keskin geçiş.
- Orta derecede ortak-komşu ağırlıklandırması parçalanmayı artırıyor (kümelenmiş ağlarda).
- Yapısal benzerlik, aynı-görüş tercihi azalsa da sosyal öneriden daha parçalı.
- Bağlantı arttıkça etki azalıyor.

## Sınırlar

Soyut simülasyon; ikili görüş; duygusal kutuplaşma yok; öneri tipleri stilize → `confidence: medium`.

## İlgili Makaleler

- [[raw/articles/2026-12-21_social-media-recommendation-algorithms-shape-polar.md|Veider vd. (2026) — Recommendation algorithms and fragmentation]]

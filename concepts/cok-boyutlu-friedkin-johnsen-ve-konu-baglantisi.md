---
type: concept
title: 'Çok Boyutlu Friedkin–Johnsen ve Konular Arası Etki (Coupling)'
description: "Bir konudaki görüş diğerine etki ederse kutuplaşma ~dörtte bire düşer ve filtre balonu daralır; öneri algoritmasının kutuplaşmayı patlatması yalnız konular bağımsızken ortaya çıkar (arXiv 2612.37380)."
tags:
- kavram
- kutuplasma
- gorus-dinamikleri
- friedkin-johnsen
- filtre-balonu
- oneri-algoritmalari
timestamp: '2026-12-23T15:30:00Z'
created: 2026-12-23
updated: 2026-12-23
sources:
- raw/articles/2026-12-22_opinion-dynamics-across-coupled-topics-a-multidime.md
related:
- filtre-baloncuklari
- sosyal-kutuplasma
- ideolojik-kutuplasma
confidence: medium
---
# Çok Boyutlu Friedkin–Johnsen ve Konular Arası Etki

**Kaynak:** Tellechea Coluccio, Petrache & Abeliuk (2026), arXiv 2612.37380.

## Model

- Her kullanıcı sabit "doğuştan" görüşünü komşularının görüşleriyle ortalar (FJ).
- **Konular arası etki:** A = C_α ⊗ W; α = konular arası etkinin aynı konu içi etkiye oranı (0–1).
- Denge tektir, geometrik yakınsar, anlaşmazlık + iç çatışmayı en aza indirir.
- α tekdüzeyse kutuplaşma **ortak mod** (α ile büyüyemez) + **kontrast modu** (α ile küçülür).

## Deneyler

- 2.545 SBM ağı (n≤400, m∈[2,5]) + Reddit r/PoliticalCompass (n=1.462, 12.015 kenar).
- Kutuplaşma **~dörtte bire** düşüyor; çatışma konulara yayılıyor.
- Filtre balonu: anlaşmazlığı azaltan önerici **α=0'da +%156'ya kadar** kutuplaşma artırıyor; **α>0'da ≤~%2,5**.
- Reddit'te α=1'de önerici amplifikasyonu **azaltmaya** dönüyor; anlaşmazlık payı %16→%7.

## Sınır

Kuramsal model; insan verisi yok; Reddit'te konular arası etki sentetik; α tekdüze; iki konu.

## İlgili

- [[concepts/oneri-algoritmalari-ve-ag-parcalanmasi.md|Öneri Algoritmaları ve Ağ Parçalanması (Veider vd. 2026)]]

- [[concepts/filtre-baloncuklari.md|Filtre Baloncukları]]
- [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma ve Dijital Platformlar]]

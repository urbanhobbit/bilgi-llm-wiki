---
type: concept
title: 'Duygusal Kutuplaşma Endeksi (Reiljan API)'
description: 'Reiljan (2020) tarafından geliştirilen, seçmenlerin kendi partilerini diğerlerinden ne kadar ayrı değerlendirdiğini ölçen ağırlıklı endeks. CSES Modül 6 için çoğaltım hattı ve 16 seçim skoru yayımlandı.'
tags:
- kavram
- kutuplasma
- olcum
- cses
timestamp: '2026-12-16T03:20:00Z'
created: 2026-12-16
updated: 2026-12-16
sources:
- raw/articles/2026-12-14_affective-polarisation-in-cses-module-6-a-replicatio.md
related:
- duygusal-kutuplasma
- sosyal-kutuplasma
confidence: medium
---

# Duygusal Kutuplaşma Endeksi (Reiljan API)

## Formül

$$\mathrm{API} = \sum_n v_n \sum_{m \ne n} (L_{nm} - L_{mn}) \frac{v_m}{1 - v_n}$$

- $L_{nm}$: $n$'e oy verenlerin $m$ partisine verdiği beğeni (0–10)
- $v_n$: $n$ partisinin resmî oy oranı
- Yüksek değer = seçmen kendi partisini diğerlerinden daha üstte konumlandırıyor
- Birey düzeyi karşılığı: `api_ind` — $n$'e oy veren için $n$'in beğeni puanı eksi diğer partilerin oy-ağırlıklı ortalama beğenisi
- Kardeş ölçü: **Wagner (2021) mesafesi** — en çok beğenilen parti eksi oy-ağırlıklı ortalama (birey düzeyi, parti kimliğinden bağımsız)

## Çoğaltım (Lenik 2026)

- 12 seçim (2007–2017, 10 ülke): yayımlanmış skorlara **en büyük sapma 1,5×10⁻⁶** — altı anlamlı hane
- CSES Modül 6: **16 seçim çalışması** + Fransa ayrı
- Kod: Stata (`run_all_ar3.do`), Zenodo `10.5281/zenodo.25188260`

## Neden önemli

İki ölçü (API ve Wagner) farklı varsayımlar yapıyor: API yalnız partililere odaklanır; Wagner tüm seçmene açar ve en çok beğenilen partiyi tek mihver sayar. Aynı sonuca varmaları sonucu sağlamlaştırır (Lenik'te popülist seçmen farkı: +0,30 `api_ind`, +0,28 Wagner).

Bkz. [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma]], [[entities/cses-org.md|CSES]].

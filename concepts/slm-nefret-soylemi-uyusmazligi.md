---
type: concept
title: 'Küçük Dil Modelleri ve Nefret Söylemi: İnsan–Model Uyuşmazlığı'
description: "14 açık SLM, 6 İspanyolca karpus, 30.218 gönderi: en iyi model macro-F1 %66,2; oracle ensemble %94,6 vs çoğunluk oyu %63,6; uyuşmazlık ima, ironi ve klişe çevresinde."
tags:
- kavram
- nefret-soylemi
- slm
- yapay-zeka
- nisanlama
- soylem-analizi
timestamp: '2026-12-22T16:20:00Z'
created: 2026-12-22
updated: 2026-12-22
sources:
- raw/articles/2026-12-19_can-small-language-models-detect-hate-speech-when-.md
related:
- yapay-zeka-yonetisimi
confidence: medium
---
# Küçük Dil Modelleri ve Nefret Söylemi

**Kaynak:** Gorostiza, Hidalgo-Tenorio & Castro (2026), arXiv 2612.32045.

## Sayılar

| Bulgu | Değer |
|---|---|
| Model | 14 açık SLM, 1,7B–20B, zero-shot |
| Karpus | 6 İspanyolca: HatEval, HaterNet, Chileno, HaSCoSVa, MisoCorpus, MigraHate |
| Gönderi | 30.218 |
| En iyi tek model | Gemma 3 (12B): macro-F1 **%66,2** |
| En zor karpus | Chileno: %51,2 (hate %6,3) |
| Oracle ensemble | **%94,6** |
| Çoğunluk oyu | %63,6 |

## Niteliksel

32 gönderi / 342 gözlem; uyuşmazlık: ima (implicature), genelleme, olumsuz değerlendirme, ironi, klişe, kültürel anlam. Üç sonuç: gold-supported, no-hate-supported, unresolved.

## İlgili

- [[entities/encarnacion-hidalgo-tenorio.md|Encarnación Hidalgo-Tenorio]]
- [[concepts/dezenformasyon.md|Dezenformasyon]]

---
type: concept
title: 'Silikon Örnekleme (Silicon Sampling)'
description: 'LLM''leri persona ile promptlayıp anket yanıtı üretme. Wulff & Cummins (2026): bu bir insan örneklemi değil, model inancının gürültülü ölçümlerinden oluşan bir prompt kalabalığı; kazanç persona''dan değil, gürültüyü ortalama almaktan geliyor.'
tags:
- kavram
- anket
- llm
- sentetik-veri
- olcum
timestamp: '2026-12-17T13:20:00Z'
created: 2026-12-17
updated: 2026-12-17
sources:
- raw/articles/2026-12-17_silicon-samples-are-a-crowd-of-prompts-not-a-sampl.md
related:
- sentetik-katilimcilar
- silikon-denekler-ve-grup-deneyi-tahmini
- sentetik-populasyonlar
confidence: medium
---

# Silikon Örnekleme

## Tanım

LLM'in "34 yaşında, üniversite mezunu, bağımsız" gibi persona'lar edinmesini isteyip anket maddelerini yanıtlatmak; 120 farklı persona'yı bir arada ortalayıp **nüfusun toplulaştırılmış yanıtını** tahmin etmek. Ticari hizmeti olan, hızla büyüyen bir yöntem.

## Wulff & Cummins (2026) tezi

**Silicon sample bir insan örneklemi değil, prompt kalabalığıdır.**

$$x_{ijk} = t_i + b_{ij} + e_{ijk}$$

- $t_i$: modelin o maddeye dair "inancı" (cevap veren merkezi değer)
- $b_{ij}$: persona promptundan gelen yanlılık
- $e_{ijk}$: decoding gürültüsü

Ortalamayla yanlılıklar ve gürültü silinir, geriye modelin inancı kalır — **wisdom of crowds / crowd within** mantığı. Promptların insanlar gibi çeşitlenmesi gerekmez, sadece **yanlılıkları farklı** olmalı.

## Kanıt (4 açık model × 3 benchmark)

| Adım | Arşiv | SocSci210 | PsychNorms |
|---|---|---|---|
| Tek örneklenmiş yanıt | 0,20 | 0,05 | 0,21 |
| 120 persona prompt ort. | 0,65 | 0,30 | 0,57 |
| **Expectation readout** | **0,70** | **0,40** | **0,63** |

- Gürültüyü azaltmak kazancın **~2/3'ü**; prompt ortalaması ~1/3'ü
- **Persona gerekmiyor:** persona 0,70 · **placebo** (evcil hayvan, kahvaltı, renk, içecek, hobi, cihaz) 0,69 · **context** (personasız) 0,64
- Altı demografik öznitelik, prompt varyasyonunun yalnızca **%14–17'si**; bağlam cümlesi tek başına %9–22
- **12 prompt** + expectation readout, 120 örneklenmiş promptu geçer (0,68) — onda bir model çağrısı
- İlk 5–20 promptluk pilot, 120 promptun doğruluğunu ±0,01–0,03 ile öngörür

## Pratik sonuç

Expectation readout (yanıt olasılıklarının ağırlıklı ortalaması) tek çağrıda gürültüyü sıfırlar; bu **açık ağırlıklı modellerde** mümkün. Kapalı modellerde örnekleme tekrarı gerekir — pahalı.

## Açık sorunlar

1. **Ölçek**: korelasyon sıralamayı doğrular, büyüklüğü değil; tahmin edilen etkiler insan etkilerinden sistematik büyük — bu paylaşılan hata ortalama alarak giderilemez
2. **Birey düzeyi**: demografik farkların küçük olduğu sonuçlarda persona bir şey katmaz
3. **Tavan belirsiz**: SocSci210 doğruluğu arşivinkinin yarısından biraz fazla; yeni çalışma seti için doğruluk varsayılamaz, insan verisiyle kontrol edilmeli

Bkz. [[concepts/sentetik-katilimcilar.md|Sentetik Katılımcılar]], [[concepts/silikon-denekler-ve-grup-deneyi-tahmini.md|Silikon Denekler ve Grup Deneyi Tahmini]].

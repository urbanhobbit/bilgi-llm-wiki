---
type: concept
title: 'Dijital İkiz Bozulmaları (Five Distortions)'
description: "LLM tabanlı birey dijital ikizleri insan yanıtlarıyla ort. r≈0,20 korele; beş sistematik bozulma: yetersiz bireyselleşme, klişeleştirme, temsil yanlılığı, ideolojik yanlılık, aşırı rasyonellik."
tags:
- kavram
- dijital-ikiz
- sentetik-veri
- llm
- metodoloji
timestamp: '2026-12-21T18:15:00Z'
created: 2026-12-21
updated: 2026-12-21
sources:
- raw/articles/2026-09-04_digital-twins-are-funhouse-mirrors-five-systematic.md
related:
- sentetik-katilimcilar
- dijital-ikizler
confidence: high
---
# Dijital İkiz Bozulmaları (Five Distortions)

**Kaynak:** Peng vd. (2026), *Science Advances* 12(36): eaeh8260 — 19 ön-kayıtlı alt çalışma, 164 sonuç, n=13.506 yanıt, 1.784 tekil katılımcı; Twin-2K-500; GPT-4.1.

## Performans

| Ölçüt | Değer |
|---|---|
| Birey düzeyi doğruluk (tam persona) | 0,748 |
| — boş persona | 0,734 |
| — demografi-only | 0,746 (p=.37, anlamlı değil) |
| Ortalama korelasyon (katılımcılar arası) | **0,197** |
| Toplulaştırılmış sapma | 0,352 SD |
| Anlamlı fark olan sonuç | 105/164 (%64) |
| SD'si insandan düşük olan sonuç | 154/164 (%93,9) |

## Beş bozulma (keşifsel)

1. **Yetersiz bireyselleşme** — ikiz boş-persona ikizine insandan daha yakın (MAD 0,175 vs 0,252).
2. **Klişeleştirme** — tam-persona ikiz demografi-only ikizine en yakın (MAD 0,132).
3. **Temsil yanlılığı** — yüksek eğitim/gelir, ılımlı görüşlü, dindar katılımcılarda daha doğru.
4. **İdeolojik yanlılık** — pro-human + pro-technology; insan fikirlerine "human aversion".
5. **Aşırı rasyonellik** — kusursuz bilgi; attraction/compromise etkileri yok; yayımlanmış klasik paradigmalarda sızıntı.

## İlgili

- [[concepts/sentetik-katilimcilar.md|Sentetik Katılımcılar]]
- [[concepts/dijital-ikizler.md|Dijital İkizler (Program Değerlendirmede)]]
- [[entities/tianyi-peng.md|Tianyi Peng]]

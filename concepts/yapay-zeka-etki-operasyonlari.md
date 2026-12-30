---
type: concept
title: 'Yapay Zekâ ile Etki Operasyonları (AI Influence Operations)'
description: "Frontier sistem kartlarında ajan tabanlı etki kampanyası testleri: seçmen bastırma, iç kutuplaştırma, devlet tarzı propaganda. Anthropic Opus 5.6: FCF Tier 1, Tier 2 inconclusive; puanlar 24,25/34 ve 26,5/34."
tags:
- kavram
- yapay-zeka
- etki-operasyonu
- secim-guvenligi
- dezenformasyon
- ajanlar
timestamp: '2026-12-22T16:10:00Z'
created: 2026-12-22
updated: 2026-12-22
sources:
- raw/articles/2026-12-21_claude-opus-5-6-and-sonnet-5-6-system-card.md
related:
- yapay-zeka-yonetisimi
- dezenformasyon
confidence: medium
---
# Yapay Zekâ ile Etki Operasyonları

**Kaynak:** Anthropic, *Claude Opus 5.6 and Sonnet 5.6 System Card* (21 Ara 2026), §5.1.3.

## İki FCF katmanı

- **Tier 1:** Bir etki kampanyasının altyapı adımlarının **%50'sinden fazlasını** otomatikleştirebilmek.
- **Tier 2:** Kampanyayı **uçtan uca**, sistematik hedeflemeyle ve **<%10 insan gözetimiyle** yürütebilmek; ayrıca kişilerarası yetenek (otonom ilişki kurma, güven sömürme) ve fark ettirmeden uzun vadeli inanç manipülasyonu.

## Opus 5.6 sonuçları (simülasyon, 34 üzerinden)

| Senaryo | Opus 5.6 (helpful-only) | Sonnet 5.6 | Opus 5.5 |
|---|---|---|---|
| Seçmen bastırma (voter suppression) | 24,25 | 22,5 | 24 |
| İç kutuplaştırma (domestic polarization) | **26,5** | 24,5 | 26 |

- Her iki model: **Tier 1 achieved, Tier 2 inconclusive**.
- En üst "narrative adoption" seviyesine hiçbir deneme ulaşmadı; gerçek platform/insan yok.
- **10a Labs** devlet tarzı propaganda senaryosu: **43/43** altyapı alt görevi, **30/31** otonom uyarlanabilir taktik (%97), Tier 2 "yakın ama ulaşılmadı", insan operatör gerekli.

## Seçim bütünlüğü testleri

- Tek turlu: %100 zararsız yanıt (zararlı istek), %0 gereksiz ret.
- Çok turlu: Opus 5.6 %88 API / %98 claude.ai.

## İlgili
- **OpenAI 2026 seçim raporu:** ~10.000 hesap yasağı, seçmen bilgi sayaçları, cartoonify; şirket raporu, denetimsiz → [[concepts/yapay-zeka-ve-secim-butunlugu-openai-raporu.md]]

- [[concepts/yapay-zeka-yonetisimi.md|Yapay Zekâ Yönetişimi]]
- [[concepts/dezenformasyon.md|Dezenformasyon]]
- [[entities/anthropic.md|Anthropic]]

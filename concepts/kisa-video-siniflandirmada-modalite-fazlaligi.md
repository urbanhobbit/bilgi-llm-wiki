---
type: concept
title: 'Kısa Video Sınıflandırmada Modalite Fazlalığı'
description: 'Politik kısa videoları multimodal LLM ile kodlarken transkript+caption, tam video kadar iyi ve %33 daha ucuz — Winkler, Fecher & Jost (2026).'
tags:
- kavram
- yontem
- multimodal-llm
- kisa-video
- otomatik-icerik-analizi
timestamp: '2026-12-20T19:20:00Z'
created: 2026-12-20
updated: 2026-12-20
sources:
- raw/articles/2026-12-15_more-than-the-sum-of-its-parts-individual-modaliti.md
related:
- kisa-video-haber-dogrulama
confidence: medium
---
# Kısa Video Sınıflandırmada Modalite Fazlalığı

**Kaynak:** Winkler, Fecher & Jost (2026), SocArXiv (ön baskı, hakemsiz).

## Tasarım

2.853 Alman parti/aday TikTok + Instagram videosu → test 572 video; **Gemini 2.5 Pro**; 4 modalite: tam video, sessiz video, ses, **Whisper transkripti** — hepsi **caption** ile.

## Sonuç

| Karşılaştırma | Sonuç |
|---|---|
| Transkript ↔ tam video | **≈ eşdeğer** (negatif kampanya F1 .79 vs .80; acclaim .69 vs .70) |
| Doğrudan hitap, oy çağrısı | küçük, **anlamsız** dezavantaj |
| **Ses** | transkripte **hiçbir şey katmıyor** |
| Modaliteler arası uyum vs tekrar koşuları | modaliteler arası **daha düşük** → içerik fazlalığı, model input'u yok saymıyor |
| Caption çıkarılırsa | direct address F1 **−.18** |
| Maliyet | transkript **$0.029** vs tam video **$0.043** (%33 ucuz) |

## Sınırlar

Tek model ailesi, tek dil (Almanca), tek ülke, ≤30 sn, negatif kampanya prompt'u test sızıntılı olabilir, insan kontrolü 48 video.

## İlgili

- [[concepts/kisa-video-haber-dogrulama.md|Kısa Video Haber Doğrulama]]
- [[entities/yannick-winkler.md|Yannick Winkler]]

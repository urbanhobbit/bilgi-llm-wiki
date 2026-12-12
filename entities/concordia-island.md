---
type: entity
title: Concordia Island (DeepMind agent sandbox)
description: 'Google DeepMind''ın yüzlerce generative agent''ı tek bir kasabada yaşatan açık uçlu simülasyon ortamı; psikometrik geçerlilik değerlendirme setiyle birlikte sunuluyor.'
tags:
- urun
- arastirma-altyapisi
- yapay-zeka
- simulasyon
timestamp: '2026-12-12T09:16:00Z'
created: 2026-12-12
updated: 2026-12-12
sources:
- raw/articles/2026-12-10_concordia-island-a-sandbox-world-for-evaluating-ps.md
confidence: high
---
# Concordia Island

[[entities/google-deepmind.md|Google DeepMind]] tarafından geliştirilen, **generative agent'ların uzun süreli (haftalar) tek bir paylaşımlı dünyada yaşadığı** açık uçlu sandbox. Yayın: 10 Aralık 2026, arXiv `2612.16981` (cs.MA / cs.AI), 41 sayfa, hakem değerlendirmesi yok.

## Deney tasarımı

- **100 agent**, iki hafta, iş/yaşam/sosyalleşme rutinleri
- **6. günde dışsal şok**, iki senaryo: (a) işgücünün yarısına otomasyon kaynaklı işten çıkarma, (b) nüfusun yarısına gasp
- **15 koşul** = 3 karar mantığı (Minimal, Rational, ESA) × 5 model (Gemma 3 27B, Gemma 4 MoE, Gemini 2.5 Flash, Gemini 3.8 Flash, Qwen3-30B-A3B)
- **Psikometri:** duygu, kişilik, yaşam memnuniyeti (SWLS) için doğrulanmış ölçekler + anlam/kimlik üzerine açık uçlu yansımalar

## Sonuç profili

| Bant | Aralık | Anlamı |
|---|---|---|
| Degenerate | <35 | döngü, sözel tik |
| Performed | 35–54 | rol yapma, düz ton |
| Legible | 55–74 | tutarlı ama fazla açık |
| Inhabited | ≥75 | yaşanmış hayat hissi |

En iyi koşul **58.9** (ESA + Gemini 2.5 Flash); **hiçbiri Inhabited bandına ulaşmıyor.** Bileşik puan aralığı 22.5–58.9.

## Neden kayda değer

Ortam, "agent simülasyonu insan psikolojisini yeniden üretiyor mu?" sorusunu ölçülebilir hâle getiriyor — ve cevabı olumsuz tarafa çekiyor: şoktan **önce** ortaya çıkan model×scaffold'e özgü komplo/gözetim takıntıları (Gemma 3 27B'de davranışın %11–12'si; Qwen3-30B-A3B ESA'da ~%49'u). Ayrıntı: [[concepts/sentetik-agentlarin-psikometrik-gecerliligi.md|Sentetik Agentların Psikometrik Geçerliliği]].

## Bağlam

- Üst başlık: [[concepts/sentetik-toplum-ve-llm-simulasyonu.md|Sentetik Toplum ve LLM Simülasyonu]]
- Kardeş yaklaşım: [[concepts/sentetik-populasyonlar.md|Sentetik Popülasyonlar]]

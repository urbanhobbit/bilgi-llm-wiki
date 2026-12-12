---
type: raw_article
title: 'Concordia Island: A Sandbox World for Evaluating Psychology with Generative
  Agents'
description: Google DeepMind'ın Concordia Island çalışması, yüzlerce generative agent'ın
  bir kasabada haftalarca yaşadığı açık uçlu bir simülasyon dünyası kuruyor ve bu
  simülasyonların psikolojik geçerliliğini ölç...
resource: https://arxiv.org/abs/2612.16981
tags:
- akademik
- genel
- high
timestamp: '2026-12-12T08:47:47Z'
source_file: 2026-12-12_user-links-adhoc-2.json
category: AKADEMİK ÖZEL; GENEL
priority: high
roles:
- method
- policy
published: '2026-12-10'
---

# Concordia Island: A Sandbox World for Evaluating Psychology with Generative Agents

**Author(s):** Logan Cross; Stephanie C.Y. Chan; Davide Paglieri; Brian Eoff; Krishna Somandepalli; Adam Bales; Matija Franklin; William A Cunningham; Sasha Vezhnevets; Joel Z. Leibo

**Published:** 2026-12-10

**Source:** [https://arxiv.org/abs/2612.16981](https://arxiv.org/abs/2612.16981)

## Summary

Google DeepMind'ın Concordia Island çalışması, yüzlerce generative agent'ın bir kasabada haftalarca yaşadığı açık uçlu bir simülasyon dünyası kuruyor ve bu simülasyonların psikolojik geçerliliğini ölçmek için doğrulanmış psikometrik araçlardan oluşan bir değerlendirme seti öneriyor. Deneyde 100 agent iki hafta boyunca simüle edildi; 6. günde iki dışsal şoktan biri uygulandı: işgücünün yarısına otomasyon kaynaklı işten çıkarma (kimlik şoku) ya da agent'ların yarısının telefonunun çalınması. Değerlendirme üç metrik sınıfına ayrılıyor: boylamsal takip (temel çizgiler ve şok tepkileri), psikometrik güvenilirlik/geçerlilik ve otomatik nitel analiz (çerçeve denetimi + tümevarımsal tematik kodlama). 3 karar mantığı (Minimal, Rational, ESA) × 5 temel model (Gemma 3 27B, Gemma 4 MoE, Gemini 2.5 Flash, Gemini 3.8 Flash, Qwen3-30B-A3B) = 15 koşul karşılaştırıldı. En iyi bileşim ESA + Gemini 2.5 Flash, 58.9 bileşik puanla; hiçbir koşul yazarların 'Inhabited' (≥75) bandına ulaşmıyor. Temel model kapasitesi (22.5–58.9 aralığı) karar mantığından daha belirleyici. En çarpıcı bulgu, şoktan ÖNCE ortaya çıkan model×scaffold'e özgü 'takıntı havzaları': Gemma 3 27B Rational'da davranışının %12.0'ını, ESA'da %11.3'ünü komplo/gözetim temasına ayırıyor; Qwen3-30B-A3B ESA'da davranışının ~%49.4'ünü (mahalle gözetimi %18.5 + kilit/kamera kontrolü %17.8 + şüpheli nesne inceleme %13.1) tedirginlik kümelerine harcıyor.

## Key Points

- 100 agent, 2 hafta, tek paylaşımlı dünya; açık uçlu sandbox (makalenin vizyonu 'yüzlerce agent' ama deney 100 agent).
- 6. günde iki şok: işgücünün yarısına işten çıkarma (otomasyon gerekçeli) veya nüfusun yarısına gasp — öncesi/sonrası karşılaştırma.
- 15 koşul = 3 karar mantığı (Minimal, Rational, ESA) × 5 model (Gemma 3 27B, Gemma 4 MoE, Gemini 2.5 Flash, Gemini 3.8 Flash, Qwen3-30B-A3B).
- En iyi bileşik puan 58.9 (ESA + Gemini 2.5 Flash); hiçbir koşul 'Inhabited' bandına (≥75) ulaşmıyor — bantlar: Degenerate <35, Performed 35–54, Legible 55–74, Inhabited ≥75.
- Model kapasitesi karar mantığından daha belirleyici: bileşik puan aralığı 22.5–58.9; Gemma 3 27B ESA'da 56.4 (±4.0).
- Şoktan önce komplo havzası: Gemma 3 27B Rational'da davranışın %12.0'si (konuşmaların %12.5'i), ESA'da %11.3'ü (%9.9'u) — Minimal'de yok.
- Qwen3-30B-A3B Minimal'de 'sıradan', zengin scaffold'ta tedirginlik: ESA'da %18.5 mahalle gözetimi + %17.8 kilit/kamera + %13.1 şüpheli nesne = ~%49.4.
- Şok sonrası işten çıkarılanlar modelden bağımsız olarak CV yazma, bütçe sıkma ve yerlerine gelen yöneticilerle yüzleşme davranışı gösteriyor.
- Psikometri: duygu, kişilik ve yaşam memnuniyeti (SWLS) için doğrulanmış ölçekler + anlam/kimlik üzerine açık uçlu yansımalar.
- arXiv 2612.16981, 10 Aralık 2026, 41 sayfa; cs.MA/cs.AI; hakem değerlendirmesinden geçmemiş preprint.

## Turkey Context

Türkiye'de kamuoyu araştırması ve sosyal simülasyon alanı için iki ders var: (1) Bu tür simülasyonlar 'anket ikamesi' olarak sunulduğunda psikometrik geçerlilik iddiası taşır — ama bu çalışma gösteriyor ki geçerlilik modelin değil, model+scaffold kombinasyonunun özelliği; aynı model farklı karar mantığında tamamen farklı bir 'kişilik' üretiyor. (2) Şok öncesi paranoid kayma, sentetik veriyle üretilen kamuoyu analizlerinde sistematik yanlılık riski demek: agent'ların 'gözetim' ve 'komplo' temalarına kayması, simülasyonu kuran araştırmacının fark etmediği bir çerçeveleme artefaktı. Türkiye'de agent tabanlı seçmen simülasyonu veya sentetik anket çalışmaları yapılacaksa, raporlanması gereken bir kalite ölçütü bu olmalı.

## 🏷 Retorik Roller

- 🧩 **Yöntem**
- 🏛 **Politika Önerisi**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/komplo-inanclari.md|Komplo İnançları]]
- [[concepts/sentetik-agentlarin-psikometrik-gecerliligi.md|Sentetik Agentların Psikometrik Geçerliliği]]
- [[concepts/sentetik-toplum-ve-llm-simulasyonu.md|Sentetik Toplum ve LLM Simülasyonu]]
- [[concepts/sentetik-populasyonlar.md|Sentetik Popülasyonlar]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/concordia-island.md|Concordia Island]]
- [[entities/google-deepmind.md|Google DeepMind]]
- [[entities/arxiv-org.md|Arxiv Org]]

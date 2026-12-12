---
type: concept
title: 'Sentetik Agentların Psikometrik Geçerliliği (Psychometric Validity of Generative Agents)'
description: 'Generative agent simülasyonlarının "gerçek insan psikolojisi"ni ne ölçüde yeniden ürettiğini doğrulanmış ölçeklerle test etme yaklaşımı. Concordia Island, ölçütün model değil model × scaffold bileşimi olduğunu ve şoktan önce ortaya çıkan "takıntı havzaları"nı gösteriyor.'
tags:
- kavram
- metodoloji
- simulasyon
- yapay-zeka
- olcum
timestamp: '2026-12-12T09:10:00Z'
created: 2026-12-12
updated: 2026-12-12
sources:
- raw/articles/2026-12-10_concordia-island-a-sandbox-world-for-evaluating-ps.md
related:
- sentetik-toplum-ve-llm-simulasyonu
- sentetik-populasyonlar
- olcum-araclari
- duygu-olcumu
- cok-ajanli-etnografya
confidence: medium
---

# Sentetik Agentların Psikometrik Geçerliliği

## Tanım

Sentetik agent simülasyonları (bkz. [[concepts/sentetik-toplum-ve-llm-simulasyonu.md|Sentetik Toplum ve LLM Simülasyonu]]) iki farklı iddiayla sunuluyor: **davranışsal benzeşim** ("ajanlar insan gibi davranıyor") ve **psikolojik benzeşim** ("ajanlar insan gibi hissediyor ve kendini raporluyor"). İkincisi çok daha güçlü bir iddiadır ve ayrı bir ölçüm disiplini gerektirir. Psikometrik geçerlilik, bu ikinci iddiayı doğrulanmış ölçeklerle (duygu, kişilik, yaşam memnuniyeti) sınamak demektir.

**Ölçüt üç katmanlıdır:**
1. **Yakınsak geçerlilik** — agent'ın kendi raporladığı psikometrik profil, insan normlarıyla örtüşüyor mu?
2. **Tepkisellik** — dışsal bir şoka (iş kaybı, suç) verilen duygusal tepki, insan verisindeki yön ve büyüklükle uyuşuyor mu?
3. **Bireysel farklılıklar** — ajanlar birbirinden anlamlı biçimde ayrışıyor mu, yoksa tek bir "ortalama persona"nın kopyaları mı?

## Concordia Island'ın ayırt edici bulgusu

DeepMind'ın [[raw/articles/2026-12-10_concordia-island-a-sandbox-world-for-evaluating-ps.md|Concordia Island]] çalışması, 100 agent'ı iki hafta boyunca tek bir kasabada yaşatıp 6. günde nüfusun yarısına şok uyguluyor (otomasyon kaynaklı işten çıkarma ya da gasp). Üç bulgu literatür için dönüm noktası niteliğinde:

### 1. Geçerlilik modelin değil, model × scaffold'un özelliği
3 karar mantığı (Minimal, Rational, ESA) × 5 temel model = 15 koşul. Bileşik puan aralığı **22.5–58.9** ve en iyi koşul (ESA + Gemini 2.5 Flash) bile yazarların "Inhabited" bandına (≥75) ulaşmıyor. Aynı model, farklı karar mantığı altında farklı bir "kişilik" üretiyor — yani "şu model psikolojik olarak gerçekçi" ifadesi tek başına anlamsız.

### 2. Şoktan ÖNCE ortaya çıkan takıntı havzaları (attractor basins)
En kritik bulgu: sapmalar dışsal şoktan bağımsız olarak, sadece model+scaffold kombinasyonundan doğuyor.

| Model × mantık | Şok öncesi baskın davranış |
|---|---|
| Gemma 3 27B · Rational | komplo/gözetim teması — davranışın **%12.0**'ı (konuşmaların %12.5'i) |
| Gemma 3 27B · ESA | aynı tema — davranışın **%11.3**'ü (%9.9) |
| Gemma 3 27B · Minimal | tema **yok** |
| Qwen3-30B-A3B · ESA | mahalle gözetimi %18.5 + kilit/kamera %17.8 + şüpheli nesne %13.1 ≈ **%49.4** |
| Gemini 3.8 Flash (tüm mantıklar) | ev güvenliği takıntısı; ESA'da %25.6 ile en büyük kategori |

Bu, "sentetik veri tarafsızdır" varsayımını çürütür: agent'ların gündemi, araştırmacının fark etmediği bir çerçeveleme artefaktı olarak simülasyona sızıyor.

### 3. Şok tepkisi beklenenden "insani"
İşten çıkarılan ajanlar modelden bağımsız olarak CV yazma, bütçe sıkma ve yerlerine gelen yöneticilerle yüzleşme davranışı gösteriyor; yaşam memnuniyeti 6. günde düşüyor. Yani **tepkisellik** kısmen tutuyor, **iç yaşamın inandırıcılığı** tutmuyor.

## Neden önemli

Sentetik popülasyonlarla kamuoyu ön-testi yapan her çalışma (bkz. [[concepts/sentetik-populasyonlar.md|Sentetik Popülasyonlar]], [[concepts/sentetik-odak-gruplari.md|Sentetik Odak Grupları]]) bu üç bulguyu raporlamak zorunda. Aksi hâlde "agent'lar şu politikaya %X destek verdi" bulgusu, ölçülen şeyin kamuoyu değil **scaffold'un eğilimi** olduğunu gizler.

## Açık sorular

- Takıntı havzaları prompt mühendisliğiyle giderilebilir mi, yoksa model ağırlıklarına mı gömülü?
- İnsan verisiyle hizalama (bkz. [[concepts/kullanici-simulasyonu-ve-gizli-durum-hizalamasi.md|Kullanıcı Simülasyonu]]) bu sapmaları düzeltir mi?
- "Inhabited" eşiği (≥75) evrensel mi, kültüre göre mi değişmeli? Türkçe/ Türkiye bağlamında kalibre edilmiş bir eşik yok.

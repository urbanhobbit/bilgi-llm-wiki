---
type: concept
title: LLM Çağında Replike Edilebilirlik ve Olasılıksal Standart
description: 'LLM çıktısı olasılıksal olduğu için birebir çıktı eşitliği yanlış bir doğrulama standardıdır; doğrusu sonuçların dağılımına dayanan olasılıksal standarttır. Model/prompt tercihi aşağı akış regresyon katsayısının işaretini çevirebilir; gold-label düzeltmesi geçerliliği kurtarır ama hassasiyet pahasına.'
tags:
- kavram
- metodoloji
- yapay-zeka
- olcum
- acik-bilim
timestamp: '2026-12-06T16:45:00Z'
created: 2026-12-06
updated: 2026-12-06
sources:
- raw/articles/2026-12-06_replicability-reproducibility-robustness-llm-timoneda.md
related:
- reprodusibilite-ve-replike-edilebilirlik
- kuram-operasyonellestirme-llm
- olcum-araclari
- arastirma-seffafligi-ve-acik-bilim
confidence: high
---

# LLM Çağında Replike Edilebilirlik ve Olasılıksal Standart

## Tanım

LLM ile ölçüm yapan sosyal bilim araştırmasında doğrulama sorusu klasik biçimde sorulamaz: aynı prompt aynı çıktıyı vermez. Bu yüzden **birebir çıktı eşitliği** yanlış standarttır. Timoneda & Vallejo Vera, yerine **sonuçların dağılımına dayanan olasılıksal bir standart** öneriyor.

## Klasik Ayrımın LLM'e Uyarlanması

[[concepts/reprodusibilite-ve-replike-edilebilirlik.md|NASEM (2019)]] ayrımı: reprodüsibilite = aynı veri + aynı kod; replike edilebilirlik = aynı soru, farklı çalışma. LLM bağlamında bu tanımlar zorlanıyor:

- **Model sürümü ve örnekleme sıcaklığı "kod"un parçasıdır** — ama sabitlenmesi çıktıyı sabitlemez. Yani reprodüsibilite teknik olarak imkânsıza yakın.
- Bu yüzden standart **çıktı düzeyinden dağılım düzeyine** taşınmalı: aynı mı çıktı? değil, **aynı dağılımdan mı geliyor** ve **aşağı akış çıkarımı aynı yönde mi**?

## Üç Risk

1. **Varyans → çıkarım bozulması.** LLM çıktı varyansı downstream regresyonu etkileyecek kadar büyük.
2. **İşaret değişimi.** Ölçüm tercihi (model/prompt) regresyon katsayısının **işaretini** çevirebilir. Bu, rastgele gürültü değil — bulgunun **yönünü** tersine çeviren sistematik bir risk.
3. **Örtüşen hata.** Farklı modellerin hataları örtüşüyorsa, bu rastgele hata değil **sistematik yanlılık**tır. Hata-yapısı analizi bunu teşhis eder.

## Pratik Standart

- Prompt'u **standardize script** olarak sabitle ve yayımla.
- **Encoder ve decoder** ailelerini ayrı test et — hata yapıları farklı.
- **Gold-labeled alt-örneklem** ile design-based correction yap; geçerliliği korur ama hassasiyeti düşürür.
- Hassasiyet kaybını **açık ağırlıklı modellerin stacked ensemble'ı** ile azalt.
- Hiçbiri yoksa: **model adı + sürümü + prompt + koşu sayısı** loglanmadan sonuç "reprodüse edilebilir" sayılmamalı.

## Türkiye ve KURATOR Açısından

Türkiye'de açık uçlu anket soruları, gazete içeriği ve sosyal medya giderek LLM ile kodlanıyor; gold-label disiplini standart değil. KURATOR'ün kendi sınıflandırma adımları da bu standarda tabi tutulmalı: sürüm ve prompt kaydı olmadan bülten içeriğinin tekrar üretilebilirliği iddia edilemez.

## Bağlantılı

- [[raw/articles/2026-12-06_replicability-reproducibility-robustness-llm-timoneda.md|Timoneda & Vallejo Vera — Replicability, Reproducibility, Robustness with LLMs]]
- [[concepts/reprodusibilite-ve-replike-edilebilirlik.md|Reprodüsibilite ve Replike Edilebilirlik]]
- [[concepts/kuram-operasyonellestirme-llm.md|LLM ile Kuram Operasyonelleştirme ve Kuramsal Kayma]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları]]
- [[concepts/arastirma-seffafligi-ve-acik-bilim.md|Araştırma Şeffaflığı ve Açık Bilim]]

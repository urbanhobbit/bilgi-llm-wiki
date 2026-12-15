---
type: concept
title: 'Ajan-Tabanlı Salgın Simülasyonu'
description: 'Bireyleri ajan olarak modelleyen, müdahaleleri (maske, kapanma, hareketlilik) ve metapopülasyon yapısını deneyen COVID-19 simülasyonu. Doğrusal olmayan eşikler üretiyor; ama gerçek veriyle kalibre edilmemiş.'
tags:
- kavram
- simülasyon
- ajan-tabanli-model
- salgin
- covid-19
timestamp: '2026-12-15T19:10:00Z'
created: 2026-12-15
updated: 2026-12-15
sources:
- raw/articles/2026-12-11_simulating-non-linear-epidemic-dynamics-an-agent-b.md
related:
- yapay-zeka-ile-bilimsel-modelleme
confidence: medium
---

# Ajan-Tabanlı Salgın Simülasyonu

[[raw/articles/2026-12-11_simulating-non-linear-epidemic-dynamics-an-agent-b.md|Raif vd. 2026 (arXiv 2612.19328)]] dört deneyle COVID-19 yayılımını simüle ediyor.

## Dört deney

| Deney | Parametre | Sonuç |
|---|---|---|
| **Maske etkinliği** | Bulaşma olasılığı: tekrar kullanılan profesyonel maske 0,5 · ev yapımı 0,8 · maske yok 1,0 | Maske salgın zirvesini düşürüyor; koruma malzeme kalitesiyle doğru orantılı |
| **Kapanma (circuit breaker)** | Nüfusun %0/25/50/75/95'i 20 adımdan sonra donduruluyor | **Doğrusal olmayan eşik**: hepsi ilk zirvede ~1000 aktif vaka; **%75+** zinciri kırıyor, **%50−** kırmıyor |
| **Hareketlilik** | Adım/tur: 1, 2, 5, 10 | Artış hızı ve toplam vaka artıyor; **süre** değişmiyor |
| **Üç popülasyon** | Yavaş bağlı üç alt topluluk | "Üç cisim problemi" benzeri kaotik, farklı genlikli dalgalar |

## Neden dikkat çekici

Kapanma oranı ile sonuç arasındaki ilişki **doğrusal değil**: %50 kapanma ile %0 kapanma neredeyse aynı son veriyor, %75 ise zinciri kırıyor. Bu, "biraz kapanma biraz işe yarar" fikrini soru işaretine açan bir mekanizma gösterimi.

## Kritik sınır

Model **gerçek epidemiyolojik veriyle kalibre edilmemiş**; yazarlar SIR karşılaştırmasını ve gerçek veriyle doğrulamayı **gelecek iş** olarak yazıyor. Bulaşma olasılıkları (0,5 / 0,8 / 1,0) ve kapanma oranları literatüre dayanan **varsayım**; aşı, varyant, yaş yapısı ve sağlık kapasitesi modelde yok. Sonuçlar mekanizma gösterimi olarak okunmalı, politika kanıtı olarak değil.

Bkz. [[concepts/yapay-zeka-ile-bilimsel-modelleme.md|Yapay Zeka ile Bilimsel Modelleme]].

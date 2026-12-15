---
type: raw_article
title: 'Simulating Non-Linear Epidemic Dynamics: An Agent-Based Evaluation of Intervention
  Strategies and Metapopulation Interactions'
description: Paweł B. Raif (Silesian University of Technology, tıp bilişimi), Janusz
  A. Starzyk (Ohio University / UITM Rzeszów), Przemysław Stokłosa, Marcin Kowalik,
  Renata Suchanek-Raif — **arXiv 2612.19328** (c...
resource: https://arxiv.org/abs/2612.19328
tags:
- akademik
- medium
timestamp: '2026-12-15T14:49:26Z'
source_file: 2026-12-15_user-links-adhoc-4.json
category: AKADEMİK ÖZEL
priority: medium
roles:
- method
published: '2026-12-11'
---

# Simulating Non-Linear Epidemic Dynamics: An Agent-Based Evaluation of Intervention Strategies and Metapopulation Interactions

**Author(s):** Paweł B. Raif (Silesian University of Technology); Janusz A. Starzyk (Ohio University); Przemysław Stokłosa; Marcin Kowalik; Renata Suchanek-Raif

**Published:** 2026-12-11

**Source:** [https://arxiv.org/abs/2612.19328](https://arxiv.org/abs/2612.19328)

## Summary

Paweł B. Raif (Silesian University of Technology, tıp bilişimi), Janusz A. Starzyk (Ohio University / UITM Rzeszów), Przemysław Stokłosa, Marcin Kowalik, Renata Suchanek-Raif — **arXiv 2612.19328** (cs.MA, 11 Aralık 2026, 18 s.). Çalışma bir **ajan-tabanlı model (ABM)** geliştiriyor: COVID-19 yayılımını, farklı müdahaleler ve **metapopülasyon** (birbiriyle kısmi temaslı alt topluluklar) yapısı altında simüle ediyor. Modelin mimarisi, ajan/çevre/kural tasarımı ve dört deney serisi anlatılıyor; görselleştirmeler YouTube (tablo: her deney bir oynatma listesi, toplam ~13 video) ve ek materyalde. **Dört deney:** (1) **Maske etkinliği** — bulaşma olasılığı sabit varsayımlarla üç senaryo: profesyonel maskenin tekrar kullanımı 0,5, ev yapımı maske 0,8, maske yok 1,0; maske kullanımı salgın zirvesini belirgin biçimde düşürüyor, koruma düzeyi malzeme kalitesiyle doğru orantılı. (2) **Circuit Breaker (kapanma)** — nüfusun %0, 25, 50, 75, 95'i 20 simülasyon adımından sonra 'donduruluyor'. Sonuç **doğrusal olmayan**: tüm senaryolar benzer ilk zirveye ulaşıyor (I≈1000), ancak **%75 ve üzeri** kapanma bulaş zincirini kırıyor ve t=80'de aktif vakaları sıfıra yaklaştırıyor; **%50 ve altı** virüsü baskılamıyor. (3) **Hareketlilik (mobility)** — ajanın tur başına adım sayısı 1, 2, 5, 10; hareketlilik vaka artış hızını ve toplam vakayı etkiliyor, ama **salgının süresi** üzerinde belirgin etkisi yok. (4) **Üç popülasyon** — birbirine yavaş bağlı üç alt topluluk, 'üç cisim problemi'ne benzetilen kaotik dinamik: farklı zamanlarda, farklı genlikte salgın dalgaları (ardışık dalgaları taklit etmek için). Yazarların kendi konumu: amaç gerçek veriyi açıklayan bir tahmin modeli değil, **'in-silico senaryo keşfi'** — özellikle başka yöntemlerle yakalanması zor, sezgisel olmayan yörüngeleri görmek. ⚠️ **En önemli sınır**: model **gerçek epidemiyolojik veriyle kalibre edilmemiş / doğrulanmamış**; yazarlar karşılaştırmayı (SIR ve gerçek veri) **gelecek iş** olarak yazıyor. Bulaşma olasılıkları (0,5 / 0,8 / 1,0) ve kapanma oranları literatürden gerekçelendirilmiş varsayımlar; ajan sayısı ve parametreler deneyden deneye değişiyor. Sonuçlar bir **mekanizma gösterimi** olarak okunmalı, politika kanıtı olarak değil. Hakemli değil (arXiv ön baskı); dergi ataması yok.

## Key Points

- Raif, Starzyk, Stokłosa, Kowalik, Suchanek-Raif — arXiv 2612.19328 (cs.MA, cs.AI, cs.SI), 11 Aralık 2026, 18 s., hakemli değil.
- Yöntem: ajan-tabanlı model (ABM) + metapopülasyon; Epstein'in ajan–çevre–kural çerçevesi; görselleştirmeler ek materyalde (YouTube oynatma listeleri).
- Deney 1 (maske): bulaşma olasılığı varsayımları — tekrar kullanılan profesyonel maske 0,5 · ev yapımı maske 0,8 · maske yok 1,0; maske zirveyi düşürüyor.
- Deney 2 (kapanma): %0/25/50/75/95 kapanma; ilk zirve her senaryoda I≈1000; %75+ kapanma t=80'de aktif vakayı sıfıra yaklaştırıyor, %50 ve altı baskılamıyor → doğrusal olmayan eşik.
- Deney 3 (hareketlilik): mobility 1/2/5/10 — artış hızı ve toplam vaka artıyor, salgın süresi değişmiyor.
- Deney 4 (üç popülasyon): üç yavaş bağlı alt topluluk → 'üç cisim problemi' benzeri kaotik, farklı genlikli salgın dalgaları.
- ⚠️ Model gerçek veriyle kalibre edilmemiş; SIR ve epidemiyolojik veriyle karşılaştırma 'gelecek iş' olarak yazılmış.
- ⚠️ Bulaşma olasılıkları ve kapanma oranları varsayım; aşı, varyant, yaş yapısı, sağlık kapasitesi modelde yok.
- Kanıt zinciri: t.co → fxtwitter → arXiv abs + PDF (18 s., 61.926 karakter pdftotext).

## Turkey Context

Türkiye bağlamında iki kullanımı var. (1) **Kapanma eşiği**: '%75 ve üzeri kapanma zinciri kırıyor, %50 ve altı kırmıyor' sonucu, metapopülasyon mantığıyla Türkiye'nin il bazlı kapanma/sokağa çıkma deneyimi için bir hipotez üretir — ama model kalibre edilmediği için sayılar Türkiye'ye taşınamaz. (2) **Metapopülasyon = il/ilçe yapısı**: üç alt popülasyonlu 'kaotik dalga' modeli, Türkiye gibi nüfus yoğunluğu ve hareketliliği mevsimsel (yaz göçü, tatil, deprem sonrası göç) değişen bir ülkede dalga zamanlamasını anlamak için kullanışlı bir çerçeve. Uyarı: makale Türkiye'ye değinmiyor; aktarım hipotez düzeyinde. Ayrıca model sağlık sisteminin kapasitesi, aşı, varyant ve yaş yapısını **içermiyor** — Türkiye'deki politika tartışmasına doğrudan delil olarak sokulmamalı.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/ajan-tabanli-salgin-simulasyonu.md|Ajan-Tabanlı Salgın Simülasyonu]]
- [[concepts/yapay-zeka-ile-bilimsel-modelleme.md|Yapay Zeka ile Bilimsel Modelleme]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]

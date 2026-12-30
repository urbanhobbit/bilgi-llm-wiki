---
type: concept
title: Ölçüm Araçları (Polarization Measurement)
description: Kutuplaşma ve partizanliği ölçen anket/psikometrik araçlar; bulguların araca bağımlılığı.
tags:
- kavram
- metodoloji
- olcum
- kutuplasma
timestamp: '2026-07-31T00:00:00Z'
created: '2026-07-31'
updated: '2026-12-06'
sources:
- raw/articles/2026-10-14_timoneda-synthetic-imputation-sparse-categories.md
related: []
confidence: medium
---

# Ölçüm Araçları

## Tanım
Kutuplaşma araştırmalarında kullanılan ölçüm araçları: termometreler, duygu bataryaları, sosyal mesafe ölçekleri, parti kimliği gücü ölçekleri vb.

## Önem
- **Bankert & Zingher (2026):** Partizanlik-kutuplaşma ilişkisi kullanılan ölçüm aracına göre önemli ölçüde değişiyor; bulgular araca bağımlı.
- **Holliday (2026):** Kesitsel anketler, panel verisi olmadan hardening/churn ayrımını yapamaz — ölçüm tasarımı kritik.

## LLM tabanlı ölçümde araç etkisi

Sınıflandırıcı temelli ölçümde araç etkisi bir adım daha ağırlaşıyor: Timoneda & Vallejo Vera (2026), **model/prompt tercihinin aşağı akış regresyon katsayısının işaretini çevirebildiğini** gösteriyor. Bu, Bankert & Zingher'in "bulgular araca bağımlı" tespitinin LLM versiyonu — ama sonucu daha ciddi: araç seçimi sadece etki büyüklüğünü değil, **etkinin yönünü** değiştirebilir. Düzeltme için gold-labeled alt-örneklem + olasılıksal standart gerekli. → [[concepts/llm-caginda-replike-edilebilirlik.md|LLM Çağında Replike Edilebilirlik ve Olasılıksal Standart]]

## Carlin & Love (2025): ölçüm tipolojisi ve test-retest sorunu

El kitabının 4. bölümü araçları nedensel zincire göre sınıflandırıyor: **implicit** (IAT; α≈0,8 ama test-retest r<0,5, çoğu kez <0,3) → **expressive** (duygu termometresi, sosyal mesafe, kişilik özelliği atıfları; sosyal mesafede Klar vd. 2018 karışma uyarısı) → **davranışsal** (güven oyunu; test-retest r≈0,5 — Carlin vd. 2017) → **uzman/elit** (V-Dem, PELA; geçerlilik testleri emekleme aşamasında). TRI-POL 3 dalga panelinde (Arjantin, Şili, İtalya, Portekiz, İspanya) en sevilen partiye oy verenlerin termometre puanlarının dalgalar arası korelasyonu **r = ,51**; ulusal ortalamalar tutarlı ama birey düzeyi gürültülü. Öneri: tek ölçü yerine **çok-maddeli psikometrik ölçekler**, test-retest raporlama, elit/uzman ölçümlerin yakınsak ve yapı geçerliliği. Detay: [[raw/articles/2025-07-08_measuring-affective-polarization.md]]

- **Graham (2026, OUP):** siyasi inançları ölçmede dört endişe ve yöntemleri (çok sorulu ölçek, DK, credence, liste deneyi, ekran soruları) → [[concepts/siyasi-inanclari-olcme-teknikleri.md]]

## İlgili Makaleler
- [[raw/articles/2025-07-08_measuring-affective-polarization.md|Carlin & Love (2025) — Measuring affective polarization (Handbook ch. 4)]]
- [[raw/articles/2026-07-23_partisan-hearts-polarized-minds.md|Partisan Hearts, Polarized Minds?]]
- [[raw/articles/2026-07-31_changing-partisanship-contributes-significantly-to.md|Changing Partisanship Contributes Significantly to Rising Affective Polarization]]

## Sınıflandırıcı temelli ölçümde seyrek kategori sorunu

Anket aracına bağımlılığın metin-kodlama karşılığı: **etiketli veri miktarına bağımlılık**. Seyrek bir kategori (ör. "nostaljik söylem", "dezenformasyon") az örnekle kodlandığında sınıflandırıcı hem eğitimde hem değerlendirmede zayıflıyor; ölçüm hatası aşağı-akış tahminlere taşınıyor. Timoneda (2026) bu hatayı **sentetik imputasyon** ile eğitim öncesinde azaltmayı öneriyor; Egami vd. (2023) DSL ise eğitim sonrasında düzeltme yapıyor. İkisi farklı aşamalarda çalıştığı için tamamlayıcı — ayrıntı: [[concepts/sentetik-imputasyon-seyrek-kategoriler.md]]

Temel uyarı: sentetik artırma, ölçüm aracının kendisini iyileştirmez; yalnızca az örnekli kategoride varyansı düşürür. Kategori tanımının kuramsal geçerliliği ayrı bir soru olarak durur (bkz. [[concepts/kuram-operasyonellestirme-llm.md]]).
- [[raw/articles/2026-12-06_replicability-reproducibility-robustness-llm-timoneda.md|Replicability, Reproducibility, and Robustness in Research with LLMs (Timoneda & Vallejo Vera 2026)]]
- [[concepts/llm-caginda-replike-edilebilirlik.md|LLM Çağında Replike Edilebilirlik ve Olasılıksal Standart]]

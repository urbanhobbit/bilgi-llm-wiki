---
type: raw_article
title: Silicon Samples Are a Crowd of Prompts, Not a Sample of People
description: Dirk U. Wulff (WU Vienna + Max Planck Institute for Human Development,
  Berlin) ve Jamie Cummins (Bern + Oxford), **"Silicon Samples Are a Crowd of Prompts,
  Not a Sample of People"**, ön baskı (alphaXi...
resource: https://www.alphaxiv.org/abs/2612.silicon-crowd
tags:
- akademik
- high
timestamp: '2026-12-17T15:35:21Z'
source_file: 2026-12-17_user-links-adhoc-2.json
category: AKADEMİK ÖZEL
priority: high
roles:
- method
published: '2026-12-17'
---

# Silicon Samples Are a Crowd of Prompts, Not a Sample of People

**Author(s):** Dirk U. Wulff (WU Vienna; Max Planck Institute for Human Development); Jamie Cummins (University of Bern; University of Oxford)

**Published:** 2026-12-17

**Source:** [https://www.alphaxiv.org/abs/2612.silicon-crowd](https://www.alphaxiv.org/abs/2612.silicon-crowd)

## Summary

Dirk U. Wulff (WU Vienna + Max Planck Institute for Human Development, Berlin) ve Jamie Cummins (Bern + Oxford), **"Silicon Samples Are a Crowd of Prompts, Not a Sample of People"**, ön baskı (alphaXiv `2612.silicon-crowd`, 17 Aralık 2026, 26 s.), kod/veri: `github.com/dwulff/silicon-crowd`. **Hakemli değil**, arXiv/Crossref DOI'si yok. **Çözdüğü çelişki:** demografik persona'lı sentetik örneklemler toplulaştırılmış insan davranışını yüksek doğrulukla tahmin ediyor, ama aynı persona'lar temsil ettikleri bireylere kötü uyuyor (varyansı sıkıştırıyor, grup görüşleriyle hizalanmıyor, kovaryans yapısını tutmuyor). Makale bunu **ölçüm modeliyle** açıklıyor: her prompt, modelin 'inancı'nın (belief) **gürültülü bir ölçümü**; silicon sample bir insan örneklemi değil, **prompt kalabalığı** (wisdom of crowds / crowd within). **Formel hesap:** x_ijk = t_i + b_ij + e_ijk (t = model inancı, b = persona kaynaklı yanlılık, e = decoding gürültüsü). Önerilen sonuçlar: (1) doğruluk iki bağımsız mekanizmayla artar — **decoding gürültüsünü azaltmak** ve **prompt yanlılıklarını ortalamak**; (2) persona'lar yanlılık yaratmanın yalnızca bir yolu, başka yollar da eşit veya daha iyi; (3) doğruluk, prompt sayısıyla öngörülebilir biçimde artar ve bir **tavana** yaklaşır (klasik test teorisi: r(K) = r̄_iv√K / √(1+(K−1)r̄_ii)). **Veri:** 4 açık ağırlıklı model (DeepSeek-V3-0324, Qwen3.5-122B-A10B, Gemma-3-27B-it, Phi-4-mini-instruct), 3 benchmark: çoğaltım arşivi (65 deneyden 1.455 koşul karşıtlığı), SocSci210 (44 deneyden 559 karşıtlık), PsychNorms (1.000 kelime × 5 psikodilbilimsel boyut). **Ana sayılar (korelasyon r):** tek örneklenmiş yanıt 0,20 / 0,05 / 0,21 → 120 persona prompt'un ortalaması 0,65 / 0,30 / 0,57 → **gürültüsüz beklenen yanıt (expectation readout)** 0,70 / 0,40 / 0,63. En iyi model: DeepSeek-V3 arşivde **0,80** (orijinal puanlamayla 0,83; GPT-4 0,84), Phi-4-mini SocSci210'da 0,48, DeepSeek-V3 PsychNorms'ta 0,71. **Neden işe yarıyor:** decoding gürültüsünü azaltmak kazancın **~üçte ikisi** (tek promptta 120 örneklem ortalaması 0,20 → 0,50); kalan üçte biri farklı promptları ortalamaktan geliyor. **Persona gerekmiyor:** expectation readout ile persona 0,70 / 0,69 / 0,63 · placebo (evcil hayvan, kahvaltı, renk, içecek, hobi, cihaz) 0,69 / 0,36 / 0,63 · context (personasız) 0,64 / 0,34 / 0,62. Yani 'kedi ve kahvaltı' personaları demografik olanlarla neredeyse aynı işi yapıyor. **Neden:** altı demografik öznitelik promptlar arası varyasyonun yalnızca **%14–17'sini** açıklıyor; bağlam cümlesi tek başına %9–22 (görev girişini değiştirmesine rağmen). Persona promptları daha değişken (diversity 0,39 vs 0,22) ama tek prompt doğruluğu daha düşük (0,54 vs 0,61); ikisi de benzer tavana yaklaşıyor (~0,70 vs 0,69). **Pratik sonuç:** expectation readout (cevap olasılıklarının ağırlıklı ortalaması) tek model çağrısında gürültüyü sıfırlıyor; **12 persona prompt** 120 örneklenmiş prompt'un doğruluğunu aşıyor (0,68 / 0,38 / 0,61) — onda biri model çağrısıyla. İlk 5–20 promptluk bir pilot, 120 promptun doğruluğunu ±0,01–0,03 hatayla öngörüyor. Tavanın %95'ine ulaşmak için ortalama ~6 placebo, ~10 persona prompt yeterli (arşivde). **Yazarın kendi açık sorunları:** (1) **ölçek**: korelasyon sıralamayı doğruluyor ama büyüklüğü değil; literatürde tahmin edilen etkiler insan etkilerinden sistematik olarak büyük çıkıyor — bu, tüm promptların paylaştığı bir hata, ortalama alarak giderilemez; (2) **birey-grup farkı**: demografik farkların küçük olduğu sonuçlarda persona ekleyecek bir şey vermez; (3) **tavan bilinmiyor**: SocSci210 doğruluğu arşivinkinin yarısından biraz fazlası — yeni bir çalışma seti için doğruluk **varsayılamaz**, insan verisiyle kontrol edilmelidir. Öneri: prompt setlerini 'kalibre edilmiş ölçüm aleti' gibi tasarlamak; personanın insana benzemesi değil, model inancını iyi ölçmek önemli. ⚠️ **Kanıt düzeyi:** ön baskı (hakem değerlendirmesi yok); 'Nature' tarzı format (Extended Data) ama dergi ataması teyit edilmedi. Dört açık ağırlıklı model kullanılmış (kapalı modeller cevap olasılıklarını vermediği için); bulgular kapalı modellere (GPT-4 vb.) doğrudan genellenemez — yazarlar GPT-4'ün arşiv skorunun (0,84) DeepSeek-V3'e (0,83) yakın olduğunu not ediyor.

## Key Points

- Wulff (WU Vienna/MPI Berlin) & Cummins (Bern/Oxford), 'Silicon Samples Are a Crowd of Prompts, Not a Sample of People', ön baskı, alphaXiv 2612.silicon-crowd, 26 s., 17 Aralık 2026; kod: github.com/dwulff/silicon-crowd — hakemli değil.
- Formel hesap: x_ijk = t_i + b_ij + e_ijk — prompt, model inancının gürültülü/biaslı bir ölçümü; silicon sample = prompt kalabalığı (wisdom of crowds).
- 4 model: DeepSeek-V3-0324, Qwen3.5-122B-A10B, Gemma-3-27B-it, Phi-4-mini-instruct; 3 benchmark: arşiv (65 deney, 1.455 karşıtlık), SocSci210 (44 deney, 559), PsychNorms (1.000 kelime × 5 boyut).
- Doğruluk (r): tek yanıt 0,20/0,05/0,21 → 120 persona 0,65/0,30/0,57 → expectation readout 0,70/0,40/0,63; en iyi model DeepSeek-V3 arşiv 0,80 (orijinal puan 0,83; GPT-4 0,84).
- Decoding gürültüsü kazancın ~2/3'ü; prompt ortalaması ~1/3'ü. Persona 0,70/0,69/0,63 · placebo 0,69/0,36/0,63 · context 0,64/0,34/0,62 — persona gerekmiyor.
- Demografik öznitelikler prompt varyasyonunun yalnızca %14–17'si; bağlam cümlesi %9–22. Persona diversity 0,39 vs placebo 0,22; tavan ~0,70 vs 0,69.
- Verimlilik: expectation readout tek çağrıda gürültüyü sıfırlar; 12 persona prompt 120 örneklenmiş promptu geçer (0,68/0,38/0,61); ilk 5–20 prompt 120'yi ±0,01–0,03 ile öngörür.
- Açık sorunlar: ölçek (tahminler insan etkilerinden büyük; ortalama paylaşılan hatayı gidermez), birey düzeyi, tavan neden farklı (SocSci210 arşivinkinin yarısından biraz fazla).
- Yazarların sonucu: doğru okuma 'ölçüm prosedürü' — yeni çalışma setinde doğruluk varsayılamaz, insan verisiyle kontrol edilmeli.
- Kanıt zinciri: X (@dirkuwulff) → alphaXiv sayfası (214 KB) → PDF 26 s. (65.258 karakter) doğrudan indirildi.

## Turkey Context

Türkiye'de 'sentetik seçmen / yapay zekâ ile anket simülasyonu' tartışması bu makaleyi merkeze almalı: **'sentetik örneklem Türkiye nüfusunu temsil ediyor' iddiası, yüksek toplulaştırılmış doğrulukla GEREKÇELENDİRİLEMEZ** — çünkü doğruluk persona'ların insanlara benzemesinden değil, modelin inancının etrafındaki gürültünün ortalamayla silinmesinden geliyor. 'Kedi ve kahvaltı personaları' ile demografik personalar aynı doğruluğu veriyorsa, Türkiye'de 'Türk seçmen profili' personaları eklemek de beklenen kazancı vermez. İkinci pratik ders: Türkiye'de bu tür bir simülasyon yapan araştırmacı, pahalı 120 persona çalıştırmak yerine **açık ağırlıklı bir modelde expectation readout + 10–12 prompt** kullanabilir (onda bir maliyet). ⚠️ Uyarı: çalışma Türkiye verisi içermiyor; modeller İngilizce ve açık ağırlıklı (DeepSeek-V3, Qwen, Gemma, Phi); Türkçe anket maddeleri ve Türk seçmen profiliyle doğruluk **test edilmedi**.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/silikon-ornekleme.md|Silikon Örnekleme (Silicon Sampling)]]
- [[concepts/sentetik-katilimcilar.md|Sentetik Katılımcılar (Synthetic Respondents)]]
- [[concepts/silikon-denekler-ve-grup-deneyi-tahmini.md|Silikon Denekler ve Grup Deneyi Tahmini]]
- [[concepts/media-literacy-fact-checking.md|Media Literacy and Fact-Checking (Medya Okuryazarlığı ve Doğrulama)]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/dirk-wulff.md|Dirk U. Wulff]]

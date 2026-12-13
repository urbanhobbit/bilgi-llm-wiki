---
type: raw_article
title: 'Total Simulated Survey Error: Designing and Diagnosing Survey Responses from
  Large Language Models'
description: 'Sen vd., anket metodolojisindeki ''Total Survey Error'' (TSE) geleneğini
  LLM''lere taşıyarak **Total Simulated Survey Error (TS²E)** çerçevesini öneriyor:
  LLM''in ürettiği anket yanıtlarındaki hataları, a...'
resource: https://arxiv.org/abs/2609.10280
tags:
- akademik
- genel
- high
timestamp: '2026-12-13T14:13:28Z'
source_file: 2026-12-13_user-links-adhoc-1.json
category: AKADEMİK ÖZEL; GENEL
priority: high
roles:
- method
published: '2026-11-16'
---

# Total Simulated Survey Error: Designing and Diagnosing Survey Responses from Large Language Models

**Author(s):** Indira Sen; Georg Ahnert; Leah von der Heyde; Jana Lasser; Bernd Weiß; Markus Strohmaier

**Published:** 2026-11-16

**Source:** [https://arxiv.org/abs/2609.10280](https://arxiv.org/abs/2609.10280)

## Summary

Sen vd., anket metodolojisindeki 'Total Survey Error' (TSE) geleneğini LLM'lere taşıyarak **Total Simulated Survey Error (TS²E)** çerçevesini öneriyor: LLM'in ürettiği anket yanıtlarındaki hataları, anket yaşam döngüsünün üç aşamasına yerleştiriyor — (1) saha öncesi: specification (yapı geçerliliği), representation, persona construction; (2) saha: sampling, articulation (soru ifadesi), response generation, hidden measurement; (3) saha sonrası: response processing, adjustment. Çerçevenin ikinci katkısı, LLM anketlerini insan anketleriyle karşılaştırırken ortaya çıkan **değerlendirme safsatalarını** adlandırması: Ground Truth Fallacy (insan anketini 'altın standart' saymak — oysa anket verisinin kendisi de TSE taşır ve eğitim verisi kirlenmesi performansı şişirebilir), Single Best Metric Fallacy (tek metrikle karar vermek) ve Context Drift Fallacy. Ampirik kısımda 2024 ABD başkanlık seçiminde oy tercihi simüle ediliyor; referans veri ANES ön-seçim anketi (5.071 katılımcı: Trump, Harris veya oy vermeyecek). Multiverse tasarımıyla 2 soru ifadesi × 4 persona tipi × 6 açık ağırlıklı model (LLaMA-3.1-8B/3.3-70B, OLMo-3-7B/3.1-32B, Qwen3-VL-8B/30B-A3B) × 3 yanıt işleme × 2 düzeltme = **288 konfigürasyon** karşılaştırılıyor. Sonuç çarpıcı: ortalama ağırlıklı F1 **0.605** (±0.14), ama en iyi konfigürasyon **F1 0.827 / TVD 0.060**, en kötü **F1 0.338 / TVD 0.506** — yani **tasarım kararları tek başına sonucu iki katına yakın değiştiriyor**. F1 ile TVD sıralaması yüksek korelasyonlu (ρ = −0.86) ama en iyi konfigürasyon metriğe göre değişiyor (F1 için JSON çıktı, TVD için serbest metin + LLM yargıcı) — 'tek metrik' safsatasının ampirik kanıtı. İdeolojik alt gruplarda performans eşitsiz: liberaller 0.75, aşırı liberaller 0.71, hafif liberaller 0.66, ortalama 0.60; ılımlılar ve hafif muhafazakârlar daha düşük. Yazarlar 5 tohum üzerinden 144 stokastik konfigürasyonun yüksek güvenilirlik gösterdiğini, ama konfigürasyonlar arası duyarlılığın yüksek olduğunu vurguluyor — bunu 'LLM'lerin kırılganlığı' olarak okuyorlar. Ek olarak, simülasyon tasarımcıları için bir dokümantasyon kontrol listesi (Ek 9.4) sunuyorlar.

## Key Points

- Çerçeve: TS²E — anket yaşam döngüsünün üç aşamasında dokuz hata bileşeni (specification, representation, persona construction / sampling, articulation, response generation, hidden measurement / response processing, adjustment).
- Kavramsal ayrım: 'digital twins' (birey düzeyi persona, ör. ANES katılımcısı) vs 'digital populations' (grup düzeyi persona, ör. 'You are a Democrat').
- Üç değerlendirme safsatası: Ground Truth Fallacy, Single Best Metric Fallacy, Context Drift Fallacy.
- Ampirik vaka: 2024 ABD başkanlık seçimi oy tercihi; referans ANES ön-seçim anketi, 5.071 katılımcı.
- Multiverse: 2 soru ifadesi × 4 persona × 6 model × 3 yanıt işleme × 2 düzeltme = 288 konfigürasyon; 144 stokastik konfigürasyon × 5 tohum.
- Modeller: LLaMA-3.1-8B, LLaMA-3.3-70B, OLMo-3-7B, OLMo-3.1-32B, Qwen3-VL-8B, Qwen3-VL-30B-A3B (açık ağırlıklı).
- Ortalama ağırlıklı F1 0.605 (±0.14), TVD 0.212 (±0.09); en iyi F1 0.827 / en kötü 0.338 → tasarım duyarlılığı çok yüksek.
- F1 ve TVD sıralaması ρ = −0.86 (p<0.001) ama 'en iyi' konfigürasyon metriğe göre değişiyor (JSON vs serbest metin + LLM yargıcı).
- Alt grup F1: liberaller 0.75, aşırı liberaller 0.71, hafif liberaller 0.66, ortalama 0.60; ılımlı ve hafif muhafazakâr gruplarda daha düşük.
- Güvenilirlik yüksek (5 tohumda stabil) ama konfigürasyonlar arası duyarlılık yüksek → yazarlar bunu 'LLM kırılganlığı' olarak yorumluyor.
- Pratik çıktı: Ek 9.4'te simülasyon dokümantasyonu için kontrol listesi.
- Statü: hakem değerlendirmesinden geçmemiş arXiv çalışma metni (v2, 17 Kasım 2026).

## Turkey Context

Türkiye'de 'sentetik anket' veya 'LLM ile kamuoyu ölçümü' iddiası taşıyan her çalışma için bu çerçeve zorunlu hale gelmeli. Üç pratik sonuç: (1) Tek bir F1/benzerlik skoru raporlamak yeterli değil — aynı veride F1 ve TVD farklı konfigürasyonu 'en iyi' ilan ediyor. Türkiye'de yapılan simülasyonlarda hem birey düzeyi (F1/κ) hem dağılım düzeyi (TVD/Wasserstein) raporlanmalı. (2) Tasarım kararları (persona tipi, soru ifadesi, çıktı formatı) sonucu 0.34–0.83 aralığında kaydırıyor — yani 'LLM seçmeni şöyle düşünüyor' bulgusu, raporlanmayan tasarım kararlarının artefaktı olabilir. (3) Alt grup eşitsizliği kritik: ılımlı seçmen ve hafif muhafazakârlar daha kötü simüle ediliyor — Türkiye'de kararsız/ılımlı seçmen tam olarak en kritik grup; simülasyon tam da orada zayıf. ANES gibi yüksek kaliteli referans veri Türkiye'de yok (TÜİK seçim anketi yayınlamıyor, panel veri kısıtlı), bu yüzden TS²E'nin 'ground truth' ayağı Türkiye'de kurulamaz — çerçeve kullanılacaksa 'ground truth yok' durumunun ayrıca tartışılması gerekir.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/toplam-simule-edilmis-anket-hatasi.md|Toplam Simüle Edilmiş Anket Hatası (TS²E)]]
- [[concepts/sentetik-populasyonlar.md|Sentetik Popülasyonlar]]
- [[concepts/sentetik-odak-gruplari.md|Sentetik Odak Grupları]]
- [[concepts/sentetik-agentlarin-psikometrik-gecerliligi.md|Sentetik Agentların Psikometrik Geçerliliği]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]

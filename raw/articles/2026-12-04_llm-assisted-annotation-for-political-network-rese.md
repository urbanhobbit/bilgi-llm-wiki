---
type: raw_article
title: 'LLM-Assisted Annotation for Political Network Research: Evidence from UN Peacekeeping
  Reports'
description: Bu preprint, yerel bir büyük dil modelinin siyasi ağ araştırmasında belge
  temelli veri üretiminde nasıl kullanılabileceğini ve bu kullanımın ağ sonuçlarını
  nasıl değiştirdiğini inceliyor. 2004–2018 ar...
resource: https://osf.io/preprints/socarxiv/vn76j_v1
tags:
- akademik
- high
timestamp: '2026-12-12T08:47:47Z'
source_file: 2026-12-12_user-links-adhoc-2.json
category: AKADEMİK ÖZEL
priority: high
roles:
- method
published: '2026-12-04'
---

# LLM-Assisted Annotation for Political Network Research: Evidence from UN Peacekeeping Reports

**Author(s):** Krerkkaiwan Kajohnkunchonlathorn

**Published:** 2026-12-04

**Source:** [https://osf.io/preprints/socarxiv/vn76j_v1](https://osf.io/preprints/socarxiv/vn76j_v1)

## Summary

Bu preprint, yerel bir büyük dil modelinin siyasi ağ araştırmasında belge temelli veri üretiminde nasıl kullanılabileceğini ve bu kullanımın ağ sonuçlarını nasıl değiştirdiğini inceliyor. 2004–2018 arası 41 Birleşmiş Milletler Liberya Misyonu (UNMIL) raporu kullanılıyor; otomatik anotasyon (L) ile insan denetimli devam (A) karşılaştırılıyor. Otomasyon Qwen3.6-35B-A3B (UD-Q4_K_M) modeliyle llama.cpp üzerinde, sıcaklık 0 ve sabit seed ile çalıştırılmış. Kişi adı birlikte-görülme ağları cümle, paragraf ve rapor ölçeğinde kuruluyor, aktörlerin kayıtlı kapasiteleri CAMEO sektörleriyle tanımlanıyor. Sonuçlar ince: L 125 kimlik üretirken A 117'ye iniyor (insan denetimi birleştiriyor), ama bağlantı sayısı ölçeğe göre farklı yönde değişiyor — paragrafta 186→196 ve cümlede 116→128 artarken rapor ölçeğinde 929→887 düşüyor. İzole aktörler 27→21'e, bileşen sayısı 38→30'a iniyor, en büyük bileşen 73→75'e çıkıyor. 108 eşleşen kişi arasında derece sıralaması yüksek korelasyonlu kalıyor; yani 'lider aktörler' istikrarlıyken ağın üyeliği, bağlantısallığı ve atfedilen temsil değişiyor. Sınırlı bir referans setine karşı exact-span F1 L için 0.830, A için 0.885 — ama referans yalnızca 25 mention içeriyor, önceki maruziyetten etkilenmiş ve kaynakta desteklenen iki ismi kaçırıyor; dolayısıyla bu skorlar bağımsız doğruluk değil, uyuşma ölçüsü.

## Key Points

- 41 UNMIL raporu (2004–2018); otomatik anotasyon (L) vs insan denetimli devam (A) karşılaştırması.
- Otomasyon: Qwen3.6-35B-A3B UD-Q4_K_M, llama.cpp, temperature 0, seed 2060628 — yerel model, dış API yok.
- Kimlik sayısı: L 125, A 117 (insan denetimi birleştiriyor); 108 kişide bire-bir eşleşme kurulmuş.
- Ağ etkisi ölçeğe bağlı: paragraf 186→196 kenar, cümle 116→128 (artıyor) ama rapor 929→887 (düşüyor).
- İzole aktör 27→21, bileşen 38→30, en büyük bileşen 73→75, erişilebilir sıralı çift oranı 0.347→0.417.
- 108 eşleşen kişide derece sıralaması yüksek korelasyonlu: lider aktörler istikrarlı, ağın geri kalanı değişiyor.
- Exact-span F1: L 0.830, A 0.885; Entity CEAF F1 0.903/0.944 — ancak referans seti sadece 25 mention / 15 kimlik / 120 paragraf.
- Referans seti kaynakta açıkça geçen iki ismi (Johnson-Sirleaf) kaçırıyor → skorlar 'uyuşma', bağımsız doğruluk değil.
- CAMEO sektör atamaları, benzer aktör görünürlüğüne rağmen L ile A arasında farklılaşıyor (atfedilen temsil değişiyor).

## Turkey Context

Türkiye'de siyasi ağ araştırması (Elite Network Analysis, haber kaynaklı aktör ağları, TBMM/parti elitleri, yerel siyaset ağları) tam olarak bu sorunla boğuşuyor: kodlama pahalı, kodlayıcılar arası güvenilirlik düşük, LLM'e devretmek cazip. Bu makalenin Türkiye için kritik uyarısı şu: LLM anotasyonu 'aynı ağı daha ucuza' üretmiyor — ağın üyeliğini, bağlantısallığını ve atfedilen kapasiteleri değiştiriyor, üstelik bu değişimin yönü seçilen metin ölçeğine bağlı. Türkçe metinlerde bu daha da riskli: yerel LLM'in Türkçe ad varlığı tanıma ve unvan/rol çözümlemesi, İngilizce UNMIL raporlarındakinden zayıf olacak. Kodlayıcılar arası güvenilirlik (Krippendorff α) raporlanmadan LLM kodlaması bültende 'bulgu' olarak sunulmamalı.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/llm-destekli-anotasyon.md|LLM Destekli Anotasyon]]
- [[concepts/siyasi-ag-analizi.md|Siyasi Ağ Analizi]]
- [[concepts/metin-madenciligi.md|Metin Madenciliği]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/unmil.md|UNMIL (Liberya)]]
- [[entities/osf-io.md|Osf Io]]

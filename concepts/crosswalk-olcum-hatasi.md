---
type: concept
title: 'Crosswalk Ölçüm Hatası'
description: 'Farklı birimlerdeki verileri ad hoc crosswalk ile eşlemenin yarattığı nonclassical ölçüm hatası; katsayıları aşağı-yanlı saptırır. Millimet (2026) REStat.'
tags:
- kavram
- yontem
- olcum-hatasi
- ekonometri
timestamp: '2026-12-20T15:50:00Z'
created: 2026-12-20
updated: 2026-12-20
sources:
- raw/articles/2026-12-08_the-econometrics-of-crosswalks-with-an-application.md
related:
- olcum-araclari
confidence: medium
---
# Crosswalk Ölçüm Hatası

**Kaynak:** Millimet (2026), *The Econometrics of Crosswalks* (REStat, DOI 10.1162/REST.a.1905).

## Sorun

İki veri kaynağı **farklı, iç içe geçmemiş birimler** kullanıyorsa (county ↔ congressional district), araştırmacı ağırlıklı bir **crosswalk** uydurur. Bu ağırlıklar çoğu zaman **ad hoc** → ancak **nonclassical** ölçüm hatası yaratır (hata gerçek değerle **negatif korelasyonlu**; gerçek dağılımın kuyruğu kaybolur).

## Sonuçlar

- OLS tutarsız: katsayılar **attenuate** olur; çoklu regresyonda %90+ olabilir
- Land-area crosswalk: tek regresyonda **%80'e kadar** attenuation
- Simülasyon (β=1): bias **−0,1…−0,3**; z'de ölçüm hatası varsa **−0,6…−0,7**
- Klasik EIV çözümleri (Frisch bounds, model averaging, IV) **yetmiyor**

## Çözümler

- **İki specification testi** (ağırlık geçerliliği / J-testi)
- **Decomposition**: yalnız tek bir üst birime düşen alt birimlerden 'ground truth' parça
- **IV:Q4** ve **OLS:MA2** / eşit ağırlıklı ortalama

## Uygulama: Twitter → Kongre üyesi kutuplaşması (ABD)

DW-NOMINATE (110.–116. Kongre); county Twitter kullanımı (2015) → district; 4 crosswalk. Sağlam sonuç: **küçük, yalnız sosyal boyutta** (Dim 2) etki; naive sonuçlar daha büyük ve ekonomik boyuta da yayılıyor.

## İlgili

- [[concepts/olcum-araclari.md|Ölçüm Araçları]]
- [[entities/daniel-millimet.md|Daniel L. Millimet]]

---
type: concept
title: 'LLM Destekli Anotasyon (LLM-Assisted Annotation)'
description: 'Belge temelli siyasi ağ verisi üretiminde yerel bir dil modelinin ad tespiti, kimlik çözümleme ve bağlam atfı görevlerini devralması. Kritik nokta: LLM aynı ağı daha ucuza üretmiyor — ağın üyeliğini, bağlantısallığını ve atfedilen kapasiteyi değiştiriyor.'
tags:
- kavram
- metodoloji
- yapay-zeka
- metin-madenciligi
- ag-analizi
timestamp: '2026-12-12T09:12:00Z'
created: 2026-12-12
updated: 2026-12-12
sources:
- raw/articles/2026-12-04_llm-assisted-annotation-for-political-network-rese.md
related:
- siyasi-ag-analizi
- metin-madenciligi
- olcum-araclari
- kuram-operasyonellestirme-llm
confidence: medium
---

# LLM Destekli Anotasyon

## Tanım

Siyasi ağ araştırmasında ham malzeme belgedir: BM raporları, parlamento tutanakları, haber metinleri, parti yayınları. Bu belgelerden ağ verisi üretmek üç sıralı görevden geçer:

1. **Ad tespiti** — metindeki aktörleri (kişi, kurum) bulma
2. **Kimlik çözümleme** — "Johnson-Sirleaf", "Ellen Johnson-Sirleaf", "the President" gibi varyantları tek aktöre bağlama
3. **Bağlam atfı** — aktöre rol/kapasite etiketi verme (CAMEO sektörleri: askeri, sivil, diplomatik…)

LLM destekli anotasyon, bu üç görevi yerel bir modele devretmek demektir. Cazip görünmesinin nedeni maliyet: elle kodlama pahalı ve kodlayıcılar arası güvenilirlik düşük.

## UNMIL kanıtı

[[raw/articles/2026-12-04_llm-assisted-annotation-for-political-network-rese.md|Kajohnkunchonlathorn (SocArXiv 2026)]] 41 UNMIL raporunu (2004–2018) otomatik (L) ve insan denetimli (A) hattan geçiriyor. Otomasyon Qwen3.6-35B-A3B, llama.cpp, temperature 0, sabit seed — yani tekrarlanabilir bir yerel kurulum.

**Ana bulgu: denetim ağı küçültüyor ama bağlantıyı artırıyor — ve yön metin ölçeğine bağlı.**

| Ölçek | L (otomatik) | A (insan denetimli) | Yön |
|---|---|---|---|
| Aktör sayısı | 125 | 117 | ↓ birleşme |
| Cümle kenarı | 116 | 128 | ↑ |
| Paragraf kenarı | 186 | 196 | ↑ |
| **Rapor kenarı** | **929** | **887** | **↓** |
| İzole aktör (paragraf) | 27 | 21 | ↓ |
| Bileşen (paragraf) | 38 | 30 | ↓ |
| En büyük bileşen | 73 | 75 | ↑ |

Yani "LLM anotasyonu ağı bozar" da yanlış, "aynı ağı verir" de. **Aynı yöntem, farklı ölçekte ters yönde etki ediyor** — çünkü değişen şey, iki bahsin "bağlantılı" sayılması için gereken bağlam penceresi.

## Ölçüm tuzağı: uyuşma ≠ doğruluk

Exact-span F1 L için **0.830**, A için **0.885**; Entity CEAF F1 0.903 / 0.944. Kulağa güçlü geliyor. Ama referans seti (R) **yalnızca 25 mention, 15 kimlik, 120 paragraf** içeriyor; üstelik:
- Araştırmacının **önceki maruziyeti** var (kendi kodlamasından türetilmiş),
- Kaynakta açıkça geçen **iki ismi kaçırıyor** ("Johnson-Sirleaf", S/2006/743 ve S/2009/411).

Bu nedenle skorlar **bağımsız doğruluk değil, uyuşma** ölçüsü. Bu ayrım, LLM kodlamasını "insan kodlayıcıyla %88 uyumlu" diye raporlayan çalışmaların tamamı için geçerli bir uyarı.

## Yöntemsel sonuç

- **Kodlayıcılar arası güvenilirlik (Krippendorff α / Cohen κ)** raporlanmadan F1 tek başına yeterli değil.
- **Downstream etki** raporlanmalı: sadece NER/F1 değil, ağın derece sıralaması, izole sayısı, bileşen yapısı.
- Lider aktörler istikrarlı kalabiliyor (108 eşleşen kişide derece korelasyonu yüksek) ama **ağın geri kalanı ve atfedilen temsil değişiyor** — yani "en önemli aktörler aynı" tesellisi, ağ analizinin asıl çıktısını kurtarmıyor.

## Türkiye notu

Türkçe metinde bu risk daha yüksek: yerel LLM'in Türkçe ad varlığı tanıma, unvan çözümleme (Sayın, Sn., Bakan Yrd.) ve partisiz/kurumsal aktör ayrımı İngilizce UNMIL raporlarındakinden zayıf olacak. Bkz. [[concepts/metin-madenciligi.md|Metin Madenciliği]], [[concepts/kuram-operasyonellestirme-llm.md|Kuram Operasyonelleştirme (LLM)]].

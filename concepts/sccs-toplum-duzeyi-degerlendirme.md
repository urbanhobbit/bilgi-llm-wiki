---
type: concept
title: 'Toplum Düzeyi Değerlendirme (SCCS Profili)'
description: 'LLM ile üretilen yapay toplumları, Standart Kültürlerarası Örneklem (SCCS) değişkenleri üzerinden 37 boyutlu bir profile çevirip gerçek toplumlarla kıyaslama çerçevesi. Hashimoto vd. (2026): simülasyonların %86''sı SCCS uzayında tipik değil.'
tags:
- kavram
- simulasyon
- llm
- olcum
- metodoloji
timestamp: '2026-12-18T10:20:00Z'
created: 2026-12-18
updated: 2026-12-18
sources:
- raw/articles/2026-10-09_characterizing-llm-artificial-societies-with-the-s.md
related:
- sentetik-toplum-ve-llm-simulasyonu
- silikon-ornekleme
- ajan-tabanli-salgin-simulasyonu
confidence: medium
---

# Toplum Düzeyi Değerlendirme (SCCS Profili)

## Neden gerekli

LLM simülasyonlarının geçerliliği **fenomen-düzeyinde** test edilir ("bu veri yapısını yeniden üretiyor mu?"). Ama simülasyon bir fenomeni tutturduğunda **etrafında nasıl bir toplumsal konfigürasyon oluştuğu** görünmez — özellikle LLM ajanlar tek bir karar modeliyle birden çok alanda davranış ürettiği için "yan ürün"ler kaçırılır.

## Çerçeve (Hashimoto vd. 2026)

1. Simülasyon loglarından değişken-bazlı **kanıt paketi** çıkar
2. Bir **LLM annotator** (GPT-5.6), her SCCS değişkeninin tanımına göre kodu atar (kanıt yetersizse NA)
3. Her yapay toplum için **37 boyutlu SCCS profili**
4. Gerçek toplumlarla **Gower mesafesi** + hiyerarşik kümeleme; "yenilik" (novelty) = 5 en yakın gerçek komşuya medyan mesafe

## Bulgular (80 yapay toplum, avcı-toplayıcı simülasyonu)

| Öğe | Değer |
|---|---|
| Annotator–insan uyumu | tam uyum **%62,5** · Spearman **ρ = 0,866** (592 öğe) |
| Gerçek toplum novelty | 0,202 ± 0,035 (95. yüzdelik 0,255) |
| Tipik olmayan yapay toplum | **69/80 = %86,3** (95. yüzdelik üstü) |
| Aşırı temsil edilen kod | 8 değişken: gerçekte ≤%10, simülasyonda ≥%50 |
| En güçlü tasarım etkisi | **LLM backend 0,401** > kaynak 0,259 > persona 0,220 > tohum 0,186 |

**Örnek aşırı temsiller:** "avlanma geçimin %20'si" gerçekte %6,3 → simülasyonda %50; "yemek paylaşımı" %3,3 → %67,5; "bakıcı kayıtsızlığı en düşük düzey" %0 → %93,2.

## Yorum

- Simülasyon ayarlarında **belirtilmeyen** özellikler oluşuyor — "neyi simüle ettiğin kadar, **hangi modelle** simüle ettiğin de sonucu değiştiriyor"
- Etkiler **etkileşimli**: üç yönlü model tahmin kaybını %5,7 düşürüyor (geçimde %15,4)
- Yazarların uyarısı: farklılık **tanımlayıcı**, geçerlilik kanıtı değil; tek ortam, 37 değişken, tek annotator

Bkz. [[concepts/sentetik-toplum-ve-llm-simulasyonu.md|Sentetik Toplum ve LLM Simülasyonu]], [[concepts/silikon-ornekleme.md|Silikon Örnekleme]].

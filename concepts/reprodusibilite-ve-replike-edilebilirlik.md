---
type: concept
title: Reprodüsibilite ve Replike Edilebilirlik
description: 'İki ayrı bilimsel doğrulama standardı: reprodüsibilite aynı veri + aynı yöntem/kod ile tutarlı sonuç elde etmek; replike edilebilirlik aynı bilimsel soruya farklı çalışmalarda tutarlı sonuç elde etmektir. Replike edilemezlik her zaman hata değil, bazen keşfin öncüsüdür.'
tags:
- kavram
- metodoloji
- acik-bilim
- arastirma-seffafligi
timestamp: '2026-12-06T06:25:00Z'
created: 2026-12-06
updated: 2026-12-06
sources:
- raw/articles/2019-09-20_reproducibility-and-replicability-in-science-nasem.md
related:
- arastirma-seffafligi-ve-acik-bilim
- siyaset-bilimi-metodolojisi
confidence: high
---

# Reprodüsibilite ve Replike Edilebilirlik

## Tanım

NASEM (2019) konsensüs raporunun kurduğu ayrım, sosyal bilimlerde sıkça karıştırılan iki standardı ayırır:

> **Reprodüsibilite:** *Aynı* girdi verisi; hesaplama adımları, yöntemleri ve kodu; ve analiz koşulları kullanılarak **tutarlı sonuçlar** elde etmek.

> **Replike edilebilirlik:** **Aynı bilimsel soruyu** yanıtlamayı amaçlayan *farklı* çalışmalarda **tutarlı sonuçlar** elde etmek.

## Neden Ayrım Kritik

Ayrım iki farklı **hata kaynağına** ve iki farklı **düzeltici politikaya** işaret eder:

- **Reprodüsibilite başarısızlığı** → hesaplama sorunu. Düzeltme: kod ve veri paylaşımı, ortam belgeleme (container, sürüm kilitleme), hesaplamalı defterler. KURATOR açısından: LLM aracılı analizlerde model sürümü ve prompt değişkenliği yeni bir reprodüsibilite katmanı ekliyor.
- **Replike edilebilirlik başarısızlığı** → bilimsel iddianın sağlamlığı sorunu. Düzeltme: çoklu çalışma, ön-kayıt, çok-merkezli tasarım, replikasyon fonları.

İkisini karıştırmak iki farklı kısa devre üretir: kodu çalışmayan bir çalışmayı "bilimsel olarak çürütülmüş" saymak; farklı örneklemde tutmayan bir bulguyu "hesaplama hatası" saymak.

## Replike Edilemezlik = Hata Değil

Raporun en önemli nüansı: iki hesaplama arasındaki reprodüsibilite beklentisi görece nettir, ama **replike edilebilirlik beklentileri daha inceliklidir** ve bazı durumlarda **replike edilemezlik bilimsel keşif sürecine yardımcı olabilir**. Değiştirici (moderator) değişkenler — örneklem, kültür, zaman, ölçüm aracı — farklıysa bulgunun tutmaması, mekanizmanın kendisi hakkında bilgi taşır.

## Sosyal Bilimlerde Pratik Karşılığı

- Anket ölçümünde aynı veride aynı skoru üretememek → **reprodüsibilite** sorunu (ör. ölçüm artefaktı, skorlama kuralı farkı).
- Aynı kavramı farklı ülkede/ankette ölçünce aynı yapıyı bulamamak → **replike edilebilirlik** sorunu (ör. ölçek eşdeğerliği, kültürel fark).
- Bkz. [[concepts/siyaset-bilimi-metodolojisi.md|Siyaset Bilimi Metodolojisi]] — anket araçları, ölçüm ve çok düzeyli modeller başlıkları.

## Türkiye'de Durum

Türkiye'de replikasyon kültürü lisansüstü düzeyde zayıf; tezler ve makaleler özgün veri üretimine teşvik ediliyor, doğrulama çalışmaları akademik kariyer açısından düşük getirili sayılıyor. Kavramsal ayrımın en ucuz kazancı **yöntem eğitimi**: "kod çalışmadı" ile "bulgu tutmadı" arasındaki farkı netleştirmek.

## Bağlantılı

- [[raw/articles/2019-09-20_reproducibility-and-replicability-in-science-nasem.md|Reproducibility and Replicability in Science (NASEM 2019)]]
- [[concepts/arastirma-seffafligi-ve-acik-bilim.md|Araştırma Şeffaflığı ve Açık Bilim]]
- [[concepts/siyaset-bilimi-metodolojisi.md|Siyaset Bilimi Metodolojisi]]

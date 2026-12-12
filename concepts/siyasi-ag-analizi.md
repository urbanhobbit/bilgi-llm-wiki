---
type: concept
title: 'Siyasi Ağ Analizi (Document-Based Political Network Analysis)'
description: 'Belgelerden aktör ve ilişki çıkararak siyasi ağlar kurma yaklaşımı: birlikte-görülme ağları, aktör kimliği çözümleme, kapasite/rol atfı ve metin ölçeğinin ağ yapısına etkisi.'
tags:
- kavram
- metodoloji
- ag-analizi
- metin-madenciligi
timestamp: '2026-12-12T09:14:00Z'
created: 2026-12-12
updated: 2026-12-12
sources:
- raw/articles/2026-12-04_llm-assisted-annotation-for-political-network-rese.md
related:
- llm-destekli-anotasyon
- metin-madenciligi
- elit-etnografisi-erisim
confidence: medium
---

# Siyasi Ağ Analizi (Belge Temelli)

## Tanım

Siyasi ağ analizi, aktörleri düğüm, aralarındaki ilişkileri kenar olarak modeller; sonra merkezilik, yoğunluk, bileşen yapısı ve kümelenme üzerinden siyasi yapı hakkında çıkarım yapar. Belge temelli varyantta kenarlar **birlikte anılma**dan türetilir: aynı cümlede/paragrafta/raporda geçen iki aktör bağlantılı sayılır.

**Kritik tasarım kararları:**
1. **Metin ölçeği** — cümle mi, paragraf mı, rapor mu? (bkz. aşağıdaki bulgu)
2. **Kimlik çözümleme** — unvan + soyadı + tam ad varyantları tek düğüme bağlanmalı
3. **Kapasite atfı** — aktörün hangi rolde göründüğü (askeri/sivil/diplomatik, CAMEO)
4. **İzole aktörler** — ağa hiç bağlanmayan ama metinde geçen aktörler korunmalı mı?

## Ölçek, bulguyu tersine çevirebiliyor

[[raw/articles/2026-12-04_llm-assisted-annotation-for-political-network-rese.md|UNMIL çalışması]] aynı korpus üzerinde üç ölçekte ağ kuruyor ve **kenar sayısı değişiminin yönü ölçeğe göre ters dönüyor**: cümle ve paragrafta insan denetimi kenarları artırıyor (116→128; 186→196), rapor ölçeğinde azaltıyor (929→887). Sebep: büyük bağlam penceresinde iki aktörün "birlikte anılması" çok daha kolay, dolayısıyla denetim gereksiz bağları ayıklıyor.

Bu, ağ analizinde raporlanması zorunlu bir bilgi: **hangi ölçekte çalıştığını yazmayan bir ağ bulgusu tekrarlanamaz.**

## Aktör istikrarı yanıltıcı olabilir

108 eşleşen aktörde derece sıralaması yüksek korelasyonlu kalıyor — yani "kim merkezde" sorusunun cevabı büyük ölçüde sabit. Ama aynı veride:
- Aktör sayısı 125'ten 117'ye iniyor (birleşme),
- İzole aktör 27'den 21'e, bileşen 38'den 30'a düşüyor,
- Erişilebilir sıralı çift oranı 0.347'den 0.417'ye çıkıyor.

Yani **liderlik yapısı istikrarlıyken ağın dokusu değişiyor.** Yalnızca "top-10 aktör aynı" diye yöntemi doğrulanmış saymak hatalı.

## Nerede kullanılır

- Uluslararası örgüt arşivleri (BM, AB, AGİT raporları)
- Parlamento tutanakları ve komisyon kayıtları
- Haber korpuslarından elit ağları
- Kurumsal/yatırım ağları (lexis, açık veri)

Türkiye özelinde: TBMM tutanakları, yerel meclis kararları, parti yayınları ve haber arşivleri bu yöntemin doğal korpusu; ama Türkçe ad varyantları (unvan + ad + soyad sıralaması) kimlik çözümlemeyi zorlaştırıyor. Otomasyon tarafı için bkz. [[concepts/llm-destekli-anotasyon.md|LLM Destekli Anotasyon]].

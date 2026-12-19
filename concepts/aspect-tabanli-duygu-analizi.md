---
type: concept
title: 'Yön-Özellikli Duygu Analizi (Aspect-Based Sentiment Analysis, ABSA)'
description: 'Bir metinde geçen birden çok varlığa (aspect) ayrı ayrı duygu kutupluluğu atayan NLP yöntemi. Siyasi metinlerde aynı cümlede bir aktöre olumlu, diğerine olumsuz duygu ölçmeye izin verir; bağımlılık ayrıştırması ile cümle–aspect çiftlerine ayrılır.'
tags:
- kavram
- metodoloji
- nlp
- metin-madenciligi
- duygu-analizi
timestamp: '2026-12-18T17:50:00Z'
created: 2026-12-18
updated: 2026-12-18
sources:
- raw/articles/2026-12-14_mapping-affective-polarization-in-youtube-shorts-a.md
related:
- metin-madenciligi
- duygusal-kutuplasma
confidence: medium
---

# Yön-Özellikli Duygu Analizi (ABSA)

Bir metinde birden çok varlığa (**aspect**) ayrı ayrı duygu kutupluluğu (negatif / nötr / pozitif) atayan NLP yaklaşımı. Klasik cümle-düzeyi duygu analizinden farkı: "Both have been shut by **Israel** since **Hamas** launched an attack" cümlesinde Israel'e nötr, Hamas'a negatif duygu kodlayabilmesi.

## Boru hattı (Miehling 2026'daki kullanım)

1. **Bağımlılık ayrıştırması**: aspect terimi sözdizimsel baş (head) veya temel argüman mı?
2. Cümle → aspect–cümle çiftlerine böl (bir cümle birden çok çift üretebilir)
3. İnce ayarlı model (DeBERTa-v3-large-absa-v1.1 / PyABSA) ile her çift için duygu tahmini
4. İnsan etiketli alt örneklemle doğrulama (κ, α)

## Nerede işe yarar, nerede yaramaz

- **İşe yarar:** siyasi iletişimde "aynı mesajda kime olumlu, kime olumsuz" ayrımı; kutuplaşma göstergesi olarak duygu asimetrisi.
- **Sorunlar:** sınıf dengesizliği (bazı aspect'ler için pozitif örnek neredeyse yok), ironi/alaycı dil, sınırlı aspect sözlüğü (terim listesi araştırmacının seçimi), **nedensel iddia üretemez** — gözlemsel duygu madenciliği.

Bkz. [[concepts/metin-madenciligi.md|Metin Madenciliği]], [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma]].

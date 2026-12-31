---
type: raw_article
title: Social Media Recommendation Algorithms Shape Polarization and Fragmentation
  in an Adaptive Voter Model
description: '**Fabian Veider**, **Georg Jäger** (Department of Environmental Systems
  Sciences, University of Graz), **Bao Quoc Tang** (Department of Mathematics and
  Scientific Computing, University of Graz) — **"S...'
resource: https://arxiv.org/abs/2601.14319
tags:
- akademik
- normal
timestamp: '2026-12-31T04:08:07Z'
source_file: 2026-12-30_user-links-adhoc-58.json
category: AKADEMİK ÖZEL
priority: normal
roles:
- result
published: '2026-12-21'
---

# Social Media Recommendation Algorithms Shape Polarization and Fragmentation in an Adaptive Voter Model

**Author(s):** Veider, Jäger, Tang

**Published:** 2026-12-21

**Source:** [https://arxiv.org/abs/2601.14319](https://arxiv.org/abs/2601.14319)

## Summary

**Fabian Veider**, **Georg Jäger** (Department of Environmental Systems Sciences, University of Graz), **Bao Quoc Tang** (Department of Mathematics and Scientific Computing, University of Graz) — **"Social Media Recommendation Algorithms Shape Polarization and Fragmentation in an Adaptive Voter Model"**, **arXiv:2601.14319 [physics.soc-ph]**, v1 19 Ocak 2026, **v2 21 Aralık 2026** (29 s., 15 şekil), CC BY 4.0; **ön-baskı**. Digest (25 Ara 2026) başlığı: "Social Media Recommendation Algorithms Shape Polarization and Fragmentation in an Adaptive Voter Model".

**Tez:** Öneri algoritmaları **kimi gördüğümüzü** belirliyor; ama **görüş kutuplaşması** ve **ağ parçalanması** üzerindeki etkilerini ayrıştırmak zor. Yazarlar üç öneri tipini **uyarlanabilir (adaptive) voter modeli**nde **bağ yeniden-düzenleme (link-rewiring)** kuralı olarak haritalıyor: **sosyal öneri** (arkadaşın arkadaşını örnekleme, `p_l`), **yapısal benzerlik önerisi** (ortak komşu sayısına göre ağırlıklandırma, `p_c`), **rastgele öneri** (`p_g`); ayrıca algoritmaların **aynı-görüş tercihi** değiştiriliyor. Ağ topolojileri: **Erdős–Rényi, Watts–Strogatz, Barabási–Albert**. Ölçümler: **homofili H** (komşuların aynı görüşte olma oranı), **mıknatıslanma |M|** (nüfus düzeyi dengesizlik), **yankı odası sayısı EC** (≥2 düğümlü, bağlı, aynı-görüş bileşenler), **en büyük bileşen s1**, yakınsama süresi τ, derece dağılımı.

**Bulgular:**
- **Sosyal ve yapısal-benzerlik önerileri**, ağı **çok sayıda küçük yankı odasına** parçalıyor; **rastgele yeniden-düzenleme** ise **iki bileşene** keskin bir geçiş üretiyor.
- **Düşük ortalama derecede** iki yerel kural **benzer** parçalanma veriyor. **Orta derecede**, ortak-komşu ağırlıklandırması parçalanmayı **artırıyor** — en çok **kümelenmiş (clustered) ağlarda**; **yapısal benzerlik**, aynı-görüş tercihi azaltıldığında bile **sosyal öneriden daha parçalı** kalıyor.
- **Bağlantı arttıkça** (yüksek ortalama derece) etki azalıyor ve üç öneri tipi **benzer davranışa** yakınsıyor.
- Sonuç: "**Filtre balonu / yankı odası**" etkisi yalnız **algoritmanın türüne** değil, **ağ yoğunluğu ve kümelenmesine** de bağlı; "sosyal öneri = ılımlı" varsayımı doğru değil — **arkadaşın arkadaşı (p_l) mekanizması da parçalıyor**.

**Neden önemli:** (1) Kutuplaşma modelleri genelde **içerik sıralaması**nı (ne görüyorum?) değiştirir; burada **bağ kurma** (kimi görüyorum?) üzerinden **ağ parçalanması** ölçülüyor → öneri sistemlerinin **sosyal grafik üzerindeki** etkisi. (2) **Homofili + sosyal etki + algoritma** üçlüsü birlikte modelleniyor. (3) "Rastgele öneri daha iyi" **daha az parçalanma** anlamına geliyor ama **iki kutuplu (iki bileşenli)** bir yapıya yol açıyor — parçalanma azalsa da **iki kutuplu kutuplaşma** artabilir; yazarlar "sharper transition into two components" diyerek bunu not ediyor.

**Sınırlar/eleştiri:** (1) **Soyut simülasyon**: gerçek platform verisi yok (N=100 gibi küçük ağlar; parametre taraması); dış geçerlilik düşük. (2) **İki görüş** (binary) voter modeli — gerçek görüş uzayı çok boyutlu; **duygusal kutuplaşma** (beğenmeme/duygu) yok, yalnız **görüş uyumu**. (3) Öneri tipleri **stilize** (arkadaşın arkadaşı, ortak komşu, rastgele); TikTok/YouTube sıralayıcıları gibi **içerik-tabanlı** sistemler kapsam dışı. (4) **Bağ yeniden-düzenleme** "kullanıcı takip değiştirir" varsayıyor; platform otomatik önerisi ile kullanıcı seçimi karışıyor. (5) **Ön-baskı**, hakem yok; v2 (21 Ara 2026) 35,9 Mb — büyük revizyon, sonuçların hangi kısmı v1'den v2'ye değişti belirsiz. (6) **"Polarization" terimi** görüş uyumu için kullanılıyor; sosyal medyada "kutuplaşma" genelde duygusal/partizan; ölçümler farklı. (7) **EC sayısı** tanımı "≥2 düğümlü bağlı aynı-görüş bileşen" — yalıtılmış tekil düğümler sayılmıyor; sonuçlar tanıma duyarlı olabilir.

**Digest doğrulaması:** Digest yalnız başlık + üç satırlık alıntı vermiş ("Recommendation algorithms shape whom users encounter…") — makale künyesi ve bulgu **doğru** ✅; ancak digest'in "social media evidence" başlığı altına koyması yanıltıcı: bu **ampirik sosyal medya kanıtı değil, soyut ağ simülasyonu** 🟡.

## Key Points

- Veider, Jager & Tang (arXiv 2601.14319v2, 21 Ara 2026): oneri algoritmalari adaptive voter modelinde bag-yeniden duzenleme olarak modelleniyor.
- Uc tip: sosyal (arkadasin arkadasi, p_l), yapisal benzerlik (ortak komsu, p_c), rastgele (p_g); aglar: ER, WS, BA.
- Olcum: homofili H, mıknatıslanma |M|, yanki odasi sayisi EC (>=2 dugumlu bagli ayni-gorus bilesen), en buyuk bilesen s1, yakinsama suresi.
- Sosyal ve yapisal-benzerlik onerileri agi cok sayida kucuk yanki odasina parcaliyor; rastgele yeniden-duzenleme iki bilesene keskin gecis yapiyor.
- Dusuk derecede iki yerel kural benzer; orta derecede ortak-komsu agirliklandirmasi parcalanmayi artiriyor (ozellikle kumelenmis aglarda).
- Yapisal benzerlik, ayni-gorus tercihi azaltilsa bile sosyal oneriden daha parcali kaliyor.
- Baglanti arttikca etki azaliyor ve uc algoritma benzesiyor.
- Sinirlar: soyut simulasyon, ikili gorus, duygusal kutuplasma yok, oneri tipleri stilize, on-baski (v2 buyuk revizyon), EC tanimi duyarlı.

## Turkey Context

**Türkiye geçmiyor**; Graz'da soyut ağ simülasyonu. Türkiye için:

- **Öneri algoritmaları ve yankı odası:** Türkiye'de X/TikTok/Instagram'da **siyasi içerik önerileri**nin kutuplaşmaya etkisi üzerine **ampirik çalışma yok**; bu model, "sosyal öneri (arkadaşın arkadaşı) de parçalar" sonucuyla **platform müdahalesi** tartışmasında uyarıcı: yalnız içerik sıralaması değil, **kimin kime bağlandığı** da risk.
- **Ağ yoğunluğu:** Model, bağlantı arttıkça algoritma etkisinin azaldığını söylüyor; Türkiye'de **küçük, kümelenmiş siyasi ağlar** (ör. parti tabanı, cemaat/tarikat ağları, sivil toplum) bu anlamda **daha kırılgan** olabilir — test edilmemiş.
- **Uyarı:** Soyut model, iki görüşlü, duygusal kutuplaşma yok; Türkiye'de **doğrudan kanıt değil**, hipotez üretici.

## 🏷 Retorik Roller

- 📊 **Bulgular**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/oneri-algoritmalari-ve-ag-parcalanmasi.md|Öneri Algoritmaları ve Ağ Parçalanması]]
- [[concepts/cok-boyutlu-friedkin-johnsen-ve-konu-baglantisi.md|Çok-Boyutlu Friedkin–Johnsen ve Konu Bağlantısı]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/fabian-veider.md|Fabian Veider]]
- [[entities/georg-jager.md|Georg Jäger]]
- [[entities/bao-quoc-tang.md|Bao Quoc Tang]]
### 🧠 İlgili Kavramlar
- [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma (Affective Polarization)]]
- [[concepts/filtre-baloncuklari.md|Filtre Balonları (Filter Bubbles)]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
- [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma ve Dijital Platformlar]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]

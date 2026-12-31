---
type: raw_article
title: 'Opinion Dynamics Across Coupled Topics: A Multidimensional Friedkin-Johnsen
  Model of Polarization, Disagreement, and Algorithmic Filtering'
description: '**Isabela Tellechea Coluccio** (Universidad de Chile + CENIA), **Mircea
  Petrache** (Pontificia Universidad Católica de Chile + CENIA), **Andrés Abeliuk**
  (Universidad de Chile + CENIA) — **"Opinion Dy...'
resource: https://arxiv.org/abs/2612.37380
tags:
- akademik
- medium
timestamp: '2026-12-23T14:48:47Z'
source_file: 2026-12-23_user-links-adhoc-2.json
category: AKADEMİK ÖZEL
priority: medium
roles:
- method
published: '2026-12-22'
---

# Opinion Dynamics Across Coupled Topics: A Multidimensional Friedkin-Johnsen Model of Polarization, Disagreement, and Algorithmic Filtering

**Author(s):** Isabela Tellechea Coluccio; Mircea Petrache; Andrés Abeliuk

**Published:** 2026-12-22

**Source:** [https://arxiv.org/abs/2612.37380](https://arxiv.org/abs/2612.37380)

## Summary

**Isabela Tellechea Coluccio** (Universidad de Chile + CENIA), **Mircea Petrache** (Pontificia Universidad Católica de Chile + CENIA), **Andrés Abeliuk** (Universidad de Chile + CENIA) — **"Opinion Dynamics Across Coupled Topics: A Multidimensional Friedkin–Johnsen Model of Polarization, Disagreement, and Algorithmic Filtering"**, arXiv **2612.37380** [cs.SI, cs.CY], gönderim **22 Ara 2026** (rev. 23 Ara), **33 s.**, tam PDF açık indirildi ve okundu (138.132 kr). Tweet: NetScience (23 Ara 2026). **Hesaplamalı/kuramsal makale — insan deneyi yok.** 
**Soru:** Kutuplaşma ve filtre balonu modelleri genelde kişiyi **tek görüşlü** sayar; oysa insanlar birbiriyle ilişkili birçok konuda fikir taşır. Bir komşunun **bir konudaki** görüşü, kullanıcının **başka bir konudaki** görüşünü nasıl etkiler? 
**Model:** **çok boyutlu Friedkin–Johnsen (FJ)** — her kullanıcı kendi sabit "doğuştan" görüşü ile komşularının görüşlerini tekrarlı ortalar; ek olarak **konular arası etki (cross-topic coupling)**: A = C_α ⊗ W, yani konular arası etki aynı konu içi etkinin **α ∈ [0,1]** kadarı. Tek boyutlu FJ'nin temel sonuçları korunuyor: **tek denge**, geometrik yakınsama, **anlaşmazlık + iç çatışmayı en aza indiren** denge. 
**İki yeni mekanizma:** (1) **ortalama görüş konular arasında taşınıyor** → korunum yasasına (P + 2D + I = ‖s‖²) **ortalamanın enerjisi** terimi ekleniyor. (2) **α tekdüze olduğunda kutuplaşma ikiye ayrılıyor:** tüm konularda ortak olan ve α veya konu sayısıyla **büyüyemeyen** "ortak mod"; ve konular arası **karşıtlıkları** yakalayan, α ile **küçülen** "kontrast modu". Sonuç: kutuplaşma yalnız "kim kime bağlı"ya değil, **"konular birbirine nasıl bağlı"**ya da bağlı. 
**Deneyler — 2.545 SBM ağı (stochastic block model; n ≤ 400, m ∈ [2,5] konu) + gerçek bir iki konulu Reddit ağı:** 
• **Kutuplaşma ~dörtte bire düşüyor**; **çatışma**, toplulukların ayrıştığı konularda yoğunlaşıyor ve coupling onu konulara yayıyor. 
• **Konu-başına anlaşmazlık kırılgan:** zayıf konular-arası etki bile metriği ciddi değiştiriyor (kutuplaşmayı aynı bırakarak). 
• **Filtre balonu:** Chitra & Musco'nun (2024) anlaşmazlığı en aza indiren öneri algoritmasının çok boyutlu uyarlaması, **konular bağımsızken (α=0) kutuplaşmayı +%156'ya varan sıçramalarla artırıyor**; ancak **α>0 olan hiçbir ayarda hiçbir ağda kutuplaşma ~+%2,5'ten fazla artmıyor**. **Reddit'te güçlü coupling, algoritmanın kutuplaşma amplifikasyonunu azaltmaya çeviriyor** (teoriyle uyumlu). 
• **Reddit ağı:** r/PoliticalCompass verisi (Colacrai vd.); kullanıcılar **ekonomik (Sol/Merkez/Sağ)** ve **sosyal (Lib/Merkez/Auth)** konumlarını kendileri bildiriyor → iki konu; **n=1.462 kullanıcı, 12.015 kenar, ort. derece 16,4**; α ∈ {0; 0,25; 0,5; 0,75; 1}. Regularize edilmemiş önerici altında konu-başına anlaşmazlık payı **α=0'da %16'dan α=1'de %7'ye** düşüyor; regularize (γ=0,2) sürümde α=1'de önerici ağı neredeyse hiç değiştirmiyor (medyan ΔD_z = %0,0; ΔP_z = −%0,1). 
**Yorum (yazarlar):** platformlar belirli koşullarda **etkileşimi artırırken filtre balonu etkisini sınırlayabilir**; "konular arası bağlantı" politika tasarımında ihmal edilen bir kaldıraç. 
**Sınırlar:** FJ modeli **kuramsal/soyut** (gerçek davranış verisi yok); konular arası etki Reddit'te **sentetik olarak** eklendi (veri, kullanıcıların konular arası etkiyi gerçekten taşıyıp taşımadığını içermiyor); **α her çift komşu için aynı** varsayılıyor (tekdüze coupling); iki konu sınırı (Reddit), ölçümler büyük ölçüde SBM simülasyonları; öneri algoritması **Chitra & Musco**'nun uyarlaması ve projeksiyonlu gradyan inişiyle sınırlı; "kutuplaşma ~1/4'e düşer" sonucu model parametrelerine bağlı, **ampirik doğrulama değil**.

## Key Points

- Tellechea Coluccio (U. Chile, CENIA), Petrache (PUC Chile, CENIA), Abeliuk (U. Chile, CENIA) — arXiv 2612.37380 [cs.SI], 22 Ara 2026 (rev. 23 Ara), 33 s.
- Model: çok boyutlu Friedkin–Johnsen; konular arası etki A = C_α ⊗ W (α = konular arası etkinin aynı konu içi etkiye oranı); tek denge, geometrik yakınsama, anlaşmazlık+iç çatışmayı minimize eder.
- İki yeni mekanizma: ortalama görüş konular arasında taşınır (korunum yasasına ortalama enerjisi terimi); α tekdüzeyse kutuplaşma 'ortak mod' + 'kontrast modu'na ayrılır; ortak mod α ile büyüyemez, kontrast α ile küçülür.
- Deneyler: 2.545 SBM ağı (n≤400, m∈[2,5]) + iki konulu Reddit ağı (r/PoliticalCompass, n=1.462, 12.015 kenar, ort. derece 16,4; α∈{0,0.25,0.5,0.75,1}).
- Kutuplaşma ~dörtte bire düşüyor; çatışma toplulukların ayrıştığı konularda yoğunlaşıp coupling'le konulara yayılıyor.
- Konu-başına anlaşmazlık kırılgan: zayıf konular-arası etki bile metriği ciddi değiştiriyor.
- Filtre balonu: anlaşmazlığı azaltan önerici (Chitra & Musco uyarlaması) konular bağımsızken kutuplaşmayı +%156'ya kadar artırıyor; α>0'da hiçbir ağda artış ~+%2,5'i geçmiyor.
- Reddit'te güçlü coupling algoritmanın amplifikasyonunu azaltmaya çeviriyor; regularize (γ=0,2) sürümde α=1'de medyan ΔD_z=%0,0, ΔP_z=−%0,1.
- Sınırlar: kuramsal FJ modeli, insan verisi yok; Reddit'te konular arası etki sentetik; α tekdüze; iki konu sınırı; 'kutuplaşma 1/4'e düşer' parametreye bağlı.
- Kanıt: arXiv PDF 33 s. (1.673.186 B) indirildi, pdftotext 138.132 kr okundu.

## Turkey Context

Türkiye verisi yok (SBM simülasyonları + ABD merkezli r/PoliticalCompass ağı). **Türkiye tartışmasına katkısı:** 
- **Kavramsal kaldıraç:** "Tek eksenli kutuplaşma" ölçümlerinin (ör. sağ-sol) Türkiye gibi **çok eksenli** (laik-muhafazakâr, Kürt-Türk, ekonomik, ideolojik sembolizm) siyasi alanlarda yanıltıcı olabileceğini hatırlatıyor: konular **birbirine bağlıysa** (ör. ekonomi ↔ din) kutuplaşmanın bir kısmı "ortak mod", bir kısmı "kontrast mod" — politika yaparken hangi kısmın hedeflendiği farklı sonuç verir. 
- **Platform müdahalesi:** "anlaşmazlığı azaltan öneri algoritması" yalnız konular bağımsızken kutuplaşmayı patlatıyor; Türkiye'de seçim dönemlerinde "karşıt görüş gösteren" feed düzenlemelerinin **konu-arası bağlantı** hesaba katılmadan değerlendirilmemesi gerektiğini gösteriyor. 
- **Uyarı:** kuramsal model, insan verisi yok; Reddit'te bağlantı yapay olarak eklendi. Türkiye uygulaması için **model hipotezi**, ampirik kanıt değil.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

### 🔁 Tekrar
- **25 Ara 2026 digest tekrarı:** aynı arXiv:2612.37380 yeniden listelendi; yeni sürüm/içerik yok (v1).

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
- [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma ve Dijital Platformlar]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]
- [[entities/andres-abeliuk.md|Andrés Abeliuk]]

### 🧠 İlgili Kavramlar (ek)
- [[concepts/cok-boyutlu-friedkin-johnsen-ve-konu-baglantisi.md|Çok Boyutlu Friedkin–Johnsen ve Konular Arası Etki]]
- [[concepts/filtre-baloncuklari.md|Filtre Baloncukları]]
- [[concepts/ideolojik-kutuplasma.md|İdeolojik Kutuplaşma]]

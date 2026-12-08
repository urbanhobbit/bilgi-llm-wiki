---
type: raw_article
title: 'Using Language Models to Predict Group Experiment Results (Zhu, Hu, Lin, Tu & Pang)'
description: '**Soru:** LLM''ler insan gruplarının deneysel muamelelere nasıl tepki verdiğini öngörebilir mi? Yazarlar, Kertzer vd. (2022) dış politika deneylerinde insan katılımcılarla "silikon denekleri" karşılaştırıyor: silikon denekler üç deneyde tedavi YÖNLERİNİ doğru buluyor, ancak uyum göreve ve danışma yapısına göre değişiyor; kalibrasyon, etki büyüklüğünü yanlış tahmin etse bile silikon örneklemin bilgilendirici olabileceğini gösteriyor.'
resource: https://arxiv.org/abs/2611.36776
tags:
- kurator
- akademik
- high
- yapay-zeka
- metodoloji
- olcum
- deneysel-tasarim
timestamp: '2026-12-06T19:10:00Z'
category: AKADEMİK ÖZEL
priority: high
roles:
- method
- result
published: '2026-11-27'
confidence: medium
---

# Using Language Models to Predict Group Experiment Results

**Author(s):** Yifei Zhu, Jingtian Hu, Yinzhi Lin, Zhenhua Tu, Xun Pang (Tsinghua University — Pang ekibi)

**Published:** arXiv v1 2026-11-27. arXiv:2611.36776 [cs.CY]. Ek materyal dahil. (Yeni — v2 yok.)

**Source:** [https://arxiv.org/abs/2611.36776](https://arxiv.org/abs/2611.36776)

**Paylaşım:** @aaiashn, 6 Aralık 2026 (aynı gün Timoneda & Vallejo Vera bölümünü de paylaşan hesap).

## Summary

**Soru:** Büyük dil modelleri, **insan gruplarının** deneysel muamelelere nasıl tepki verdiğini öngörebilir mi? — Literatürdeki "LLM'ler bireysel anket yanıtlarını taklit edebilir" bulgusunun bir adım ötesi: **grup bağlamı** (danışma yapısı, müzakere, ortak karar) simüle edilebilir mi?

**Tasarım:** Kertzer, Rathbun, Reifler vd. (2022) **dış politika deneyleri** insan katılımcılarla yeniden üretiliyor; aynı muameleler **silikon deneklere** (LLM simülasyonları) uygulanıyor. Üç deney; hem **bireysel** hem **grup** koşulları.

**Bulgular:**
- **Silikon denekler insan tedavi YÖNLERİNİ yakalıyor** — üç deneyde de. Yani "muamele X etkiyi artırıyor mu azaltıyor mu" sorusunda işaret doğru.
- **Uyum göreve ve danışma yapısına göre değişiyor** (correspondence varying across tasks and advisory structures). Yani grup etkileşimi eklendiğinde silikon örneklemin sadakati düşüyor.
- **Kalibrasyon bulgusu (en önemli):** Silikon örneklemler **etki büyüklüğünü yanlış tahmin etse bile** bilgilendirici olabilir — tıpkı **yanlı insan örneklemleri** gibi. Sistematik olarak yanlış ölçek, sıfır bilgi demek değil.
- **Öneri:** LLM simülasyonu, **insan grup deneylerinde test etmeye değer muameleleri belirlemek** için kullanılmalı — yani tam ikame değil, **ön-eleme/triage** aracı.

## Anahtar Bulgular

1. Silikon denekler **tedavi yönünü** kurtarıyor (işaret doğru), büyüklüğü değil.
2. Grup koşullarında sadakat **danışma yapısına duyarlı** — grup dinamiği simülasyonun zayıf noktası.
3. "Yanlı insan örneklemi" analogisi, kalibrasyon argümanının çekirdeği: yanlılık biliniyorsa bilgi taşınabilir.
4. Kullanım önerisi mütevazı ve savunulabilir: **hangi muamelelerin insan deneyine değer olduğunu elemek**, sonucu ikame etmek değil.

## Yöntem Notu

- **Hedef veri seti:** Kertzer vd. (2022) dış politika deneyleri — bilinen, yayımlanmış, dolayısıyla insan yanıtları referans olarak mevcut.
- **Karşılaştırma:** insan vs. silikon, aynı muameleler, üç deney, bireysel + grup koşulları.
- **Kalibrasyon analizi:** etki büyüklüğü hatası ile bilgilendiricilik ayrıştırılıyor — bu, "LLM anketleri işe yarar mı" tartışmasındaki en sık yapılan hatayı (büyüklük hatası = başarısızlık) düzeltiyor.
- **Kod/veri:** arXiv'de ek materyal var; ayrı bir açık depo belirtilmemiş — reprodüsibilite açısından zayıf nokta.

## Sınırlılıklar

- **Tek literatür, tek alan.** Kertzer vd. (2022) dış politika deneyleri; iç politika, iktisat, sağlık davranışı kapsam dışı. Genellenebilirlik iddiası yok.
- **Grup simülasyonu zayıf.** Danışma yapısına duyarlılık, grup dinamiklerinin (müzakere, sosyal baskı, ortak bilgi) modellenemediğini ima ediyor — oysa "group experiment" başlıkta.
- **LLM sürümü/prompt belgelenmesi** özet düzeyinde net değil; [[concepts/llm-caginda-replike-edilebilirlik.md|olasılıksal standart]] açısından hangi model, kaç koşu raporlanmalı.
- **Kertzer vd. 2022 verisi LLM eğitim korpusunda olabilir** — **veri sızıntısı** riski. Bu, alandaki en ciddi itiraz: model muameleyi "tahmin" etmiyor, yayımlanmış sonucu **hatırlıyor** olabilir. Makale özetinde bu kontrol raporlanmıyor. [[concepts/arastirma-sonucu-tahminleme.md|Araştırma Sonucu Tahminleme]] sayfasındaki "knowledge cut-off" tuzağı burada doğrudan geçerli.
- **Silikon denek ≠ insan grup.** Grup deneylerinin asıl değeri etkileşimdir; birey simülasyonlarının toplamı etkileşim üretmez.

## Türkiye Bağlamı

Türkiye'de deneysel siyaset bilimi altyapısı (katılımcı havuzu, laboratuvar, etik kurul süreçleri) pahalı ve yavaş. Bu makalenin **triage** önerisi burada maliyet açısından cazip: bir muamelenin yönünü önce silikon deneklerle test edip, insan deneyine yalnızca umut verici olanları taşımak. Ama iki uyarı: (1) Türkiye'ye özgü muameleler (kürtaj, laiklik, mülteci karşıtlığı, seçim güvenliği) hakkında LLM'in eğitim verisi **yayın yanlılığı** taşıyor — akademik literatürde az temsil edilen bağlamlarda tahmin sistematik kayar; (2) grup dinamiği (aile baskısı, mahalle etkisi, cemaat ağları) Türkiye'de deneysel sonucu belirleyen başlıca mekanizma olabilir ve bu, simülasyonun en zayıf olduğu yer.

## İlgili

- [[concepts/silikon-denekler-ve-grup-deneyi-tahmini.md|Silikon Denekler ve Grup Deneyi Tahmini]] — bu makalenin kavram sayfası
- [[concepts/llm-caginda-replike-edilebilirlik.md|LLM Çağında Replike Edilebilirlik ve Olasılıksal Standart]] — aynı gün, aynı hesaptan; işaret vs. büyüklük ayrımı burada da merkezi
- [[concepts/arastirma-sonucu-tahminleme.md|Araştırma Sonucu Tahminleme]] — etki büyüklüğü tahmini (Vivalt); veri sızıntısı tuzağı ortak
- [[concepts/sentetik-populasyonlar.md|Sentetik Popülasyonlar ve Birey-Tabanlı Simülasyon]] — nüfus düzeyi simülasyon; bu makale grup düzeyi
- [[concepts/sentetik-odak-gruplari.md|Sentetik Odak Grupları]] — grup etkileşimi simülasyonunun kampanya versiyonu
- [[concepts/olcum-araclari.md|Ölçüm Araçları]]
- [[concepts/siyaset-bilimi-metodolojisi.md|Siyaset Bilimi Metodolojisi]]

---

## 🔗 İlgili Bağlantılar
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]
- [[entities/arxiv-org.md|arXiv]]

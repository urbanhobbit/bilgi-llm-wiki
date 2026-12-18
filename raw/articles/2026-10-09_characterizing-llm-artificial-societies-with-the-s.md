---
type: raw_article
title: Characterizing LLM Artificial Societies with the Standard Cross-Cultural Sample
description: Ryuji Hashimoto, Kai Otsubo (University of Tokyo), Giuseppe M. Ferro
  (Princeton) ve Kiyoshi Izumi (University of Tokyo), **"Characterizing LLM Artificial
  Societies with the Standard Cross-Cultural Sam...
resource: https://arxiv.org/abs/2612.23033
tags:
- akademik
- high
timestamp: '2026-12-18T14:52:47Z'
source_file: 2026-12-18_user-links-adhoc-1.json
category: AKADEMİK ÖZEL
priority: high
roles:
- method
published: '2026-10-09'
---

# Characterizing LLM Artificial Societies with the Standard Cross-Cultural Sample

**Author(s):** Ryuji Hashimoto, Kai Otsubo (University of Tokyo); Giuseppe M. Ferro (Princeton University); Kiyoshi Izumi (University of Tokyo)

**Published:** 2026-10-09

**Source:** [https://arxiv.org/abs/2612.23033](https://arxiv.org/abs/2612.23033)

## Summary

Ryuji Hashimoto, Kai Otsubo (University of Tokyo), Giuseppe M. Ferro (Princeton) ve Kiyoshi Izumi (University of Tokyo), **"Characterizing LLM Artificial Societies with the Standard Cross-Cultural Sample"**, arXiv `2612.23033` (cs.CY; IFAAMAS/AAMAS research paper track), v1, **22 s.**, arXiv kaydı 9 Eki 2026 · tweet 18 Ara 2026. **Sorun:** LLM tabanlı sosyal simülasyonların geçerliliği `fenomen-düzeyinde` test ediliyor ('bu veri yapısı gerçek hayatta da mı var?'); ama bir simülasyon belirli bir fenomeni tutturduğunda **etrafında nasıl bir toplumsal konfigürasyon oluştuğu** görünmüyor. Özellikle LLM ajanlar tek bir karar modeliyle birden fazla alanda davranış ürettiği için bu 'yan ürün'ler önemli. **Öneri:** toplum-düzeyi değerlendirme çerçevesi — simülasyon çıktısını **Standart Kültürlerarası Örneklem (SCCS)**'e (Murdock & White 1969; **186 toplum**; kodlanmış standart değişken seti) eşleyip her yapay toplumu 37 SCCS değişkeni üzerinden profillemek. Eşleme bir **LLM annotator (GPT-5.6)** ile yapılıyor; her değişken için SCCS tanımı + simülasyon loglarından çıkarılan kanıt paketi veriliyor; kanıt yetersizse NA. **Deney:** LLM tabanlı avcı-toplayıcı simülasyonu, **8 faktöryel koşul × B=10 tohum = 80 yapay toplum**: kaynak koşulu (düşük/yüksek), ajan LLM backend'i (**GPT-OSS-120B** vs **Ministral-3-14B**), persona şeması (**Big-Five** vs **Nemotron** veri-güdümlü), tohum. 37 değişken × 80 koşu = **592 koşu–değişken** öğesi. **Annotator geçerliliği (16 koşu, 592 öğe, kör insan hakem):** genel tam uyum **%62,5** · Spearman **ρ = 0,866** (SCCS'te alt alanlar: geçim %100/1,000; evlilik %81,3/1,000; bakım-ebeveynlik %45,1/0,839; çatışma-paylaşım %57,2/0,963; dedikodu %50,0/0,875). Yazarlar bunu 'kategori sınırlarında anlaşmazlık var ama sıralama sinyali güçlü' diye okuyor — bizim için ölçüm: **tam uyum %62,5** yani kodlama gürültülü. **Ana bulgular:** (1) yapay toplumlar tek bir konfigürasyona yakınsamıyor; **86,3%'i (69/80)** gerçek toplumların yenilik (novelty) dağılımının 95. yüzdelik diliminin üstünde — yani SCCS uzayında **tipik değiller** (gerçek toplum novelty ortalaması 0,202 ± 0,035; 95. yüzdelik 0,255). (2) Simülasyon ayarlarında **belirtilmeyen** özellikler de oluşuyor: 8 değişkende gerçek toplumlarda ≤%10 görülen kod, yapay toplumların ≥%50'sinde çıkmış — ör. 'avlanma geçimin %20'si' gerçekte %6,3 → simülasyonda %50; 'yemek paylaşımı' %3,3 → %67,5; 'bakıcı kayıtsızlığı en düşük düzey' %0 → %93,2. (3) **Tasarım faktörleri etkiliyor** (eşleştirilmiş çift Gower farkı): **LLM backend 0,401** (±0,069, p<.001) > **kaynak koşulu 0,259** > **persona 0,220** (p=.014) > tohum 0,186. (4) Etkiler **etkileşimli**: üç yönlü etkileşim modeli leave-one-seed-out tahmin kaybını genel **%5,7** düşürüyor (geçimde %15,4; evlilik %2,6; bakım %2,4). **Sınırlar (yazarların kendi):** tek simülasyon ortamı (avcı-toplayıcı), SCCS değişkenlerinden yalnızca ontolojiden kodlanabilen 37'si; karşılaştırma için 79 gerçek toplum (≥26 değişkeni gözlenen); tek annotator LLM + tek insan hakem (16 koşu alt örneklem); 'gerçek toplumlardan farklılık' **tanımlayıcı**, geçerlilik kanıtı değil. Kod/veri deposuna metinde rastlanmadı. 

## Key Points

- Hashimoto, Otsubo (U Tokyo), Ferro (Princeton), Izumi (U Tokyo) — arXiv 2612.23033 (cs.CY, IFAAMAS), 'Characterizing LLM Artificial Societies with the Standard Cross-Cultural Sample', 22 s., v1; arXiv kaydı 9 Eki 2026, tweet 18 Ara 2026.
- SCCS: Murdock & White (1969), 186 toplum, standart kodlanmış değişkenler; burada 37 değişken (geçim, evlilik, bakım/ebeveynlik, çatışma-paylaşım, dedikodu).
- Yöntem: simülasyon logları → kanıt paketi → GPT-5.6 annotator → her toplum için 37 boyutlu SCCS profili → Gower mesafesi + hiyerarşik kümeleme; referans 79 gerçek toplum.
- Tasarım: avcı-toplayıcı simülasyonu, 8 koşul (kaynak düşük/yüksek × backend GPT-OSS-120B/Ministral-3-14B × persona Big-Five/Nemotron) × 10 tohum = 80 toplum; 592 koşu–değişken.
- Annotator–insan uyumu: %62,5 tam uyum, ρ=.866; alanlar: geçim %100/1,00; evlilik %81,3/1,00; bakım %45,1/.839; çatışma %57,2/.963; dedikodu %50/.875.
- Novelty: gerçek toplum ort. 0,202±0,035 (95. yüzdelik 0,255; 99. 0,294); 69/80 (%86,3) yapay toplum 95. yüzdelik üstünde → SCCS uzayında tipik değil.
- Aşırı temsil: 8 değişkende gerçekte ≤%10 olan kod simülasyonda ≥%50 — avlanma %20: %6,3→%50; yemek paylaşımı: %3,3→%67,5; bakıcı kayıtsızlık: %0→%93,2; şiddet: %7,3→%62,5.
- Tasarım etkisi (eşleştirilmiş çift Gower): backend 0,401** > kaynak 0,259** > persona 0,220* > tohum 0,186; etkileşimli model kaybı %5,7 azaltıyor (geçim %15,4).
- Sınırlar: tek ortam (avcı-toplayıcı), SCCS'in yalnızca 37 değişkeni, tek LLM annotator + tek insan hakem, 16 koşu alt örneklem; farklılık tanımlayıcı, geçerlilik kanıtı değil; kod/veri linki yok.
- Kanıt zinciri: X (@qmementopsy) → arXiv abs sayfası (41 KB) + PDF 22 s. (121.718 karakter pdftotext) doğrudan indirildi.

## Turkey Context

Türkiye'den bu konuda çalışan araştırmacı için **en pratik katkı 'ölçüm çerçevesi'**: LLM simülasyonu bir fenomeni doğru tutturdu diye 'geçerli' sayılmamalı — toplumun **çok boyutlu konfigürasyonu** ayrıca ölçülmeli. Yöntem doğrudan taşınabilir: kültürlerarası karşılaştırmalı bir referans seti (SCCS) + LLM annotator + Gower mesafesi. Türkiye açısından önemli sınır: SCCS **186 (çoğunlukla tarihi/küçük ölçekli) toplum** üzerine kurulu bir etnografik veri seti; Türkiye'nin bu sette olup olmadığı **bu yazıda geçmiyor, teyit edilmedi**. Dolayısıyla 'Türk toplumu simülasyonunu SCCS ile değerlendirme' doğrudan mümkün değil; ama Türkiye'de LLM tabanlı seçmen/anlatı simülasyonu yapanlar için ders daha genel: **simülasyonun ürettiği yan alan davranışları (aile, paylaşım, çatışma) tasarım parametrelerine bağlı** — backend seçimi toplumsal çıktıyı kaynak kıtlığından bile çok değiştiriyor (0,401 vs 0,259). Bu, 'hangi modelle simüle ettiğin sonucu değiştirir' demek; Türkiye'de sentetik seçmen çalışmaları için uyarıcı bir bulgu. ⚠️ Tek bir avcı-toplayıcı simülasyonu; siyasal/kamusal davranış simülasyonlarına doğrudan genellenemez. Göçebe/halen-savaşkan toplum ölçeği Türkiye karşılaştırması için uygun değil.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/sccs-toplum-duzeyi-degerlendirme.md|Toplum Düzeyi Değerlendirme (SCCS Profili)]]
- [[concepts/sentetik-toplum-ve-llm-simulasyonu.md|Sentetik Toplum ve LLM Simülasyonu]]
- [[concepts/silikon-ornekleme.md|Silikon Örnekleme (Silicon Sampling)]]
- [[concepts/ajan-tabanli-salgin-simulasyonu.md|Ajan Tabanlı Salgın Simülasyonu]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/standard-cross-cultural-sample.md|Standard Cross-Cultural Sample (SCCS)]]
- [[entities/arxiv-org.md|Arxiv Org]]

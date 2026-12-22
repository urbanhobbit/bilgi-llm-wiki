---
type: raw_article
title: Can Small Language Models Detect Hate Speech? When Humans and Models Disagree
description: '**Aritz Gorostiza** (Malaga Üniversitesi), **Encarnación Hidalgo-Tenorio**
  & **Juan Luis Castro** (Granada Üniversitesi) — **"Can Small Language Models Detect
  Hate Speech? When Humans and Models Disag...'
resource: https://arxiv.org/abs/2612.32045
tags:
- akademik
- medium
timestamp: '2026-12-22T14:29:02Z'
source_file: 2026-12-22_user-links-adhoc-2.json
category: AKADEMİK ÖZEL
priority: medium
roles:
- method
published: '2026-12-19'
---

# Can Small Language Models Detect Hate Speech? When Humans and Models Disagree

**Author(s):** Aritz Gorostiza; Encarnación Hidalgo-Tenorio; Juan Luis Castro

**Published:** 2026-12-19

**Source:** [https://arxiv.org/abs/2612.32045](https://arxiv.org/abs/2612.32045)

## Summary

**Aritz Gorostiza** (Malaga Üniversitesi), **Encarnación Hidalgo-Tenorio** & **Juan Luis Castro** (Granada Üniversitesi) — **"Can Small Language Models Detect Hate Speech? When Humans and Models Disagree"**, arXiv **2612.32045** [cs.CL], gönderim **19 Ara 2026** (rev. 22 Ara 2026), DOI yok, 26 s., **PDF açık** indirildi ve tam metin okundu. Tweet: E. Hidalgo-Tenorio (22 Ara 2026, 15 beğeni). 
**Soru:** Küçük açık modeller (SLM) İspanyolca nefret söylemini tespit edebiliyor mu ve **altın etiketle uyuşmazlık** ne kadar "model hatası", ne kadar **yorum farkı**? 
**Veri/tasarım:** **14 açık model** (1,7B–20B parametre) — aynı **zero-shot** prompt, altı elle etiketlenmiş İspanyolca karpus: **HatEval, HaterNet, Chileno, HaSCoSVa, MisoCorpus, MigraHate** — toplam **30.218 gönderi**. İkili hate/no-hate etiketi; her modelden karar + gerekçe (rationale) isteniyor. Ek: **32 gönderi / 342 model-gönderi gözlemi** üzerinden niteliksel uyuşmazlık analizi (temsili örnek değil, teşhis amaçlı). 
**Ana sayısal bulgular:** 
• **En iyi tek model: Gemma 3 (12B), ortalama binary macro-F1 %66,2**; ama karpuslar arası büyük değişim, **tutarlı bir model hiyerarşisi yok** (HaterNet ve Chileno'da StableLM 2; HaSCoSVa'da GPT-OSS-Safeguard; MigraHate'te LLaMA 3.1 öne çıkıyor). 
• **Karpus etkisi:** Chileno en zor (maks. macro-F1 **%51,2**, sınıf dengesizliği — yalnız %6,3 hate); HaSCoSVa'da GPT-OSS-Safeguard **%76,1**. Hate oranı karpuslar arasında %6,3 (Chileno) – %76,3 (MigraHate). 
• **Ensemble:** **oracle ensemble %94,6** (hangi modelin doğru olduğunu bilen üst sınır) vs **çoğunluk oyu %63,6** → modellerin hataları tamamen örtüşmüyor, **tamamlayıcılık** yüksek. (Oracle pratikte uygulanamaz; üst sınır.) 
• **Model boyutu performansı açıklamıyor:** 4B–20B aralığında daha büyük parametre tutarlı biçimde daha yüksek F1 vermiyor. 
**Niteliksel bulgular:** uyuşmazlıklar **ima (implicature), genelleme, olumsuz değerlendirme**, ayrıca **ironi, klişe, kültürel olarak konumlanmış anlam** ile ilişkili; üç sonuç: (a) **gold-supported** (insan etiketi haklı), (b) **no-hate-supported** (model haklı — kategorik sınır/kanıt yetersizliği), (c) **unresolved** (bağlam yok, karar verilemiyor). Gerekçelerin metne dayanma düzeyi ve yorum derinliği çok değişken: bazıları kararı tekrar ediyor, bazıları ironiyi/bağlamı yakalıyor. Yazarların önerisi: **sınıflandırma başarısı ile yorum yeterliliği ayrı boyutlar**. 
**Sınırlar (yazarlar):** (1) yalnız **İspanyolca** ve **zero-shot**; prompt varyasyonu, few-shot veya farklı nefret tanımları sonucu değiştirebilir; (2) niteliksel kısım **32 gönderi/342 gözlem** — temsili değil, betimsel; (3) altın etiketlerin kendisi tartışmalı (annotator anlaşmazlığı) — yazarlar bunu örneklem hatası tahmini için kullanmıyor; (4) **MigraHate** dışındaki karpuslar model ön-eğitiminde görmüş olabilir (kontaminasyon riski); (5) tek dil ailesi (varieteler dahil). 
**Tweet iddiası:** makale bağlantısı + "#AI #discourseanalysis #hatespeech" — başlıkla uyumlu, abartı yok.

## Key Points

- Gorostiza, Hidalgo-Tenorio & Castro — arXiv 2612.32045 [cs.CL], 19 Ara 2026 (rev. 22 Ara), 26 s.; Malaga & Granada üniv.
- 14 açık SLM (1,7B–20B), zero-shot, 6 İspanyolca karpus: HatEval, HaterNet, Chileno, HaSCoSVa, MisoCorpus, MigraHate; 30.218 gönderi.
- En iyi tek model Gemma 3 (12B): ortalama binary macro-F1 %66,2; karpuslar arası değişim büyük, tutarlı hiyerarşi yok.
- Chileno en zor: maks. %51,2 (hate %6,3); HaSCoSVa'da GPT-OSS-Safeguard %76,1; hate oranı karpuslar arası %6,3–%76,3.
- Oracle ensemble %94,6 vs çoğunluk oyu %63,6 → model hataları tamamlayıcı; oracle uygulanamaz üst sınır.
- Model boyutu (4B–20B) performansı tek başına açıklamıyor.
- Niteliksel: 32 gönderi / 342 gözlem; uyuşmazlık ima, genelleme, olumsuz değerlendirme, ironi, klişe, kültürel anlamla ilişkili.
- Üç sonuç: gold-supported / no-hate-supported / unresolved; gerekçe kalitesi değişken — sınıflandırma başarısı ile yorum yeterliliği ayrı boyutlar.
- Sınırlar: tek dil, zero-shot, küçük niteliksel örnek, karpus kontaminasyon riski (MigraHate hariç).
- Kanıt: arXiv PDF 26 s. (4,87 MB) indirildi, pdftotext 74.910 kr okundu.

## Turkey Context

Türkiye verisi yok (İspanyolca karpuslar). **Türkiye için aktarım:** (a) Türkçe nefret söylemi tespitinde **aynı yöntemsel uyarı** geçerli — altın etiketler tek bir tanıma dayanıyor, modeller ima/ironi/klişelemeyi kaçırıyor; (b) **32 gönderilik niteliksel uyuşmazlık analizi** şablonu, Türkçe karpuslar (ör. TL-HS, OffensEval-TR) için doğrudan uygulanabilir; (c) **oracle %94,6 vs çoğunluk oyu %63,6** farkı, tek model yerine **çoklu-model + insan hakem** mimarisinin değerini gösteriyor — Türkiye'de kamu/STK nefret söylemi izleme sistemleri için tasarım ilkesi; (d) sınıflandırma doğruluğunu "yorum yeterliliği"nden ayırma önerisi, Türkiye'de hesaplama temelli nefret söylemi raporlarının metodoloji eleştirisi için kullanılabilir.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]
- [[entities/encarnacion-hidalgo-tenorio.md|Encarnación Hidalgo-Tenorio]]

### 🧠 İlgili Kavramlar
- [[concepts/slm-nefret-soylemi-uyusmazligi.md|Küçük Dil Modelleri ve Nefret Söylemi]]
- [[concepts/dezenformasyon.md|Dezenformasyon]]

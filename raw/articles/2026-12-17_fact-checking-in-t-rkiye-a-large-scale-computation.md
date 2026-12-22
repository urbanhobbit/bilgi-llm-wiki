---
type: raw_article
title: 'Fact-Checking in Türkiye: A Large-Scale Computational Analysis of Institutional
  Practices and Content'
description: '**Enes Altuncu** (İstanbul Üniversitesi-Cerrahpaşa, Bilgisayar Mühendisliği)
  — **"Fact-Checking in Türkiye: A Large-Scale Computational Analysis of Institutional
  Practices and Content"**, arXiv **2612...'
resource: https://arxiv.org/abs/2612.28775
tags:
- akademik
- high
timestamp: '2026-12-22T14:48:47Z'
source_file: 2026-12-22_user-links-adhoc-3.json
category: AKADEMİK ÖZEL
priority: high
roles:
- method
published: '2026-12-17'
---

# Fact-Checking in Türkiye: A Large-Scale Computational Analysis of Institutional Practices and Content

**Author(s):** Enes Altuncu

**Published:** 2026-12-17

**Source:** [https://arxiv.org/abs/2612.28775](https://arxiv.org/abs/2612.28775)

## Summary

**Enes Altuncu** (İstanbul Üniversitesi-Cerrahpaşa, Bilgisayar Mühendisliği) — **"Fact-Checking in Türkiye: A Large-Scale Computational Analysis of Institutional Practices and Content"**, arXiv **2612.28775** [cs.CL, cs.CY], v1 17 Ara 2026 / v2 18 Ara 2026, **14 s.**, **tek yazarlı**, tam PDF açık indirildi ve okundu (98.493 kr). 
**Soru:** Türkiye'nin doğrulama (fact-checking) ekosistemi — IFCN üyeleri, üye olmayanlar ve devlet kurumu **DMM** (Dezenformasyonla Mücadele Merkezi) — içerik ve pratik olarak nasıl ayrışıyor? 
**Veri:** üç kaynak birleştirilmiş — **FACTurk**, DMM bültenleri, **FACTors** — toplam **136.688 iddia düzeyinde kayıt**: **18.576 Türkçe** + 118.112 İngilizce. Dört karşılaştırma grubu:

| Grup | Kuruluş | Dönem | İddia |
|---|---|---|---|
| TR-IFCN | 3 (Teyit, Doğrula, Doğruluk Payı) | 2015–2026 | 10.410 |
| TR-nonIFCN | 3 (Malumatfuruş, Yalansavar, Günün Yalanları) | 2009–2026 | 5.356 |
| TR-State (DMM) | 1 | 2022–2026 (bireysel tarih yok) | 2.810 |
| EN-FCN (referans) | 39 | 1995–2025 | 118.112 |

**Yöntem:** meta veri analizi + tam metin NLP: çok dilli anlamsal iddia eşleme (paraphrase-multilingual-MiniLM-L12-v2, eşik 0.86; 0.80/0.90 duyarlılık), en yakın komşu çiftleri (MNN), **66 konulu** çapraz-dil konu modeli (seeds arası ARI 0.98–0.99), varlık çıkarımı (BERTurk NER), Ateşman/Bezirci–Yılmaz okunabilirlik, XLM-T duygu tonu, χ²/Cramér V, Shannon entropisi, Wilson aralıkları. 
**Ana bulgular:** 
• **Verdikt dağılımı:** DMM **%100 false**; TR-nonIFCN **%98,2 false** (kalan true); TR-IFCN çok daha geniş repertuvar (entropi **1,50** vs 1,47 EN-FCN): **%50,5 false, %38,9 misleading, %5,8 true, %4,1 mixed**. Bu geniş repertuvar **Teyit'ten**: Teyit %23,0 false, **%65,9 misleading**; Doğrula %81,0, Doğruluk Payı %86,4 oranında false diyor. → **IFCN üyeliği tek tip verdikt pratiği getirmiyor.** 
• **Reddetme:** tüm Türk kuruluşları iddiaların **%86–100'ünü** reddediyor (EN-FCN %75,1). Eşleşen iddialarda **reddetme anlaşması %97,1** (TR-IFCN–TR-nonIFCN), ama **κ 0,17–0,27** → yüksek anlaşma çoğunlukla "hemen her şey reddediliyor". Tam kategori anlaşması %55,3. 
• **Örtüşme sınırlı:** TR-IFCN iddialarının **%8,7'si** TR-nonIFCN'de, %4,3'ü EN-FCN'de, %0,7'si DMM'de karşılık buluyor; en yüksek iç örtüşme: **Doğrula iddialarının %31,7'si Teyit'te**. Ham dize eşleşmesi neredeyse yok (18 ham, 46 normalize). 
• **Üretim:** 2022–2024'te EN-FCN **+%32**, TR-IFCN **−%13** (1.764→1.528), TR-nonIFCN **−%43** (791→451); 2025: TR-IFCN 1.149, TR-nonIFCN 344. Çıktı Teyit'te (%55,3) ve Malumatfuruş'ta (%78,9) yoğunlaşıyor. 
• **Gündem:** TR-IFCN ve TR-nonIFCN **benzer** (JSD 0,15); **DMM ayrışıyor** (0,35) — gündeminin **%28,9'u İsrail'in Gazze işgali**, **%14,5'i depremler**; en az çeşitli gündem (norm. entropi **0,63** vs 0,76–0,79). Deprem ayında Türk bağımsız gruplarının konulu belgelerinin **%62–67'si**, seçim ayında **%55–58'i** olay konularında (EN-FCN %16 / %2). 
• **Aktör dengesi:** tüm Türk grupları **iktidar ittifakı** aktörlerini muhalefetten daha sık anıyor — oran **1,12** (TR-IFCN), **1,26** (TR-nonIFCN), **1,91** (DMM); yalnızca iddialarda TR-IFCN'de oran tersine dönüyor (**0,77**). En çok anılan kişi: TR-IFCN ve DMM'de **Erdoğan**, TR-nonIFCN'de **Atatürk** (%9,8 vs Erdoğan %9,5). 
• **DMM'nin yapısal farkı (doğrulama derinliği):** medyan **59 kelime / 4 cümle** (diğer gruplarda 333–444 kelime / 19–23 cümle; |δ|>0,89); iddia metnin **%16'sı** kadar (diğerlerinde %3); daha az sayı, pasif cümle **%71,4** (diğerleri %42,9–54,5), Ateşman okunabilirlik **34,3** (TR-IFCN 48,0); belgelerin **%44,5'i negatif** (TR-IFCN %86,6 / TR-nonIFCN %76,8 nötr). → "doğrulama belgesi değil, **refutation duyurusu**". 
**Sınırlar (yazar):** Türk gruplarında **kuruluş sayısı çok az** (3/3/1) → bulgular **betimsel**, IFCN üyeliği/kurum tipinin **nedensel etkisi iddia edilmiyor**; DMM bültenleri **tarihsiz** (zaman analizi dışı); iddia eşleme kesinliği **%79** (tek annotatör); konu/varlık/duygu ölçümleri bu korpusta **insan etiketiyle doğrulanmamış**; EN-FCN IFCN/EFCSN ayrımı yapmıyor; DMM metinleri kısa olduğu için MATTR vb. yapısal artefakt.

## Key Points

- Enes Altuncu (İstanbul Üniv.-Cerrahpaşa) — arXiv 2612.28775 [cs.CL], v1 17 Ara 2026 / v2 18 Ara, 14 s., tek yazarlı.
- 136.688 iddia kaydı: 18.576 Türkçe + 118.112 İngilizce; FACTurk + DMM bültenleri + FACTors birleştirilmiş.
- Gruplar: TR-IFCN 3 örgüt/10.410 iddia; TR-nonIFCN 3/5.356; TR-State (DMM) 1/2.810; EN-FCN 39/118.112.
- Verdikt: DMM %100 false; TR-nonIFCN %98,2 false; TR-IFCN %50,5 false + %38,9 misleading (Teyit %65,9 misleading).
- TR-IFCN ve EN-FCN verdikt repertuvarı geniş (entropi 1,50/1,47); IFCN üyeliği tek tip pratik getirmiyor.
- Eşleşen iddialarda reddetme anlaşması %97,1 ama κ 0,17–0,27 (hemen her şey reddediliyor); tam kategori anlaşması %55,3.
- Örtüşme: TR-IFCN iddialarının %8,7'si TR-nonIFCN'de, %4,3 EN-FCN, %0,7 DMM; Doğrula'nın %31,7'si Teyit'te.
- Üretim 2022–2024: EN-FCN +%32; TR-IFCN −%13; TR-nonIFCN −%43 (Günün Yalanları kapandı); 2025: 1.149 / 344.
- Gündem: iki bağımsız grup benzer (JSD 0,15), DMM ayrışıyor (0,35): Gazze %28,9, deprem %14,5; entropi 0,63 vs 0,76–0,79.
- Deprem ayı olay konuları: bağımsızlar %62–67 (EN-FCN %16); seçim ayı %55–58 (EN-FCN %2).
- Aktör: iktidar/muhalefet oranı 1,12 / 1,26 / 1,91 (DMM); yalnız iddialarda TR-IFCN 0,77. Erdoğan TR-IFCN+DMM'de ilk sırada; Atatürk TR-nonIFCN'de %9,8.
- DMM derinlik: medyan 59 kelime/4 cümle (diğerleri 333–444 kelime/19–23 cümle); iddia/metin %16 vs %3; pasif %71,4; Ateşman 34,3; %44,5 negatif.
- Sınırlar: 3/3/1 örgüt → betimsel, nedensel değil; DMM tarihsiz; eşleme kesinliği %79 (tek annotatör); konu/varlık/duygu doğrulanmamış.
- Kanıt: arXiv PDF 14 s. (491.342 B) indirildi, pdftotext 98.493 kr tam metin okundu.

## Turkey Context

**Türkiye'ye doğrudan Türkiye verisi — ülke ekosisteminin kapsamlı ilk hesaplamalı haritalarından biri (18.576 Türkçe iddia; 7 Türk kuruluşu + DMM).** 
- **Neden önemli:** (a) **DMM'nin** doğrulama değil **refutation** ürettiğini nicel olarak gösteriyor (59 kelime, %16 iddia/metin oranı, %100 false, %71 pasif, en negatif ton) — Türkiye'de devlet dezenformasyon kurumunun "şeffaflık" iddiasına karşı kullanılabilir bir kanıt seti; (b) **IFCN akreditasyonunun** tek tip pratik getirmediğini gösteriyor (Teyit %65,9 misleading vs Doğruluk Payı %86,4 false) — "IFCN üyesi = standart" varsayımını sınar; (c) **gündem örtüşmesi düşük** (%8,7) → bağımsız doğrulayıcılar aynı iddiaları nadiren birlikte yakalıyor, kaynak çeşitliliği gerçek bir boşluk. 
- **Seçim/deprem bağlantısı:** 2023 deprem ve seçimlerinde bağımsız grupların gündeminin %62–67 ve %55–58'i olaylara kayıyor; DMM'nin gündemi ise Gazze (%28,9) ve deprem (%14,5) ile sınırlı, **seçim dönemi gündemi neredeyse yok** (tartışma bölümündeki aktör oranları: iktidar/muhalefet 2,70 iddia düzeyinde). Bu, 2028 seçimleri öncesi **devlet doğrulaması ile bağımsız doğrulama arasındaki asimetri** için temel veri. 
- **Türkiye araştırması için yöntem:** FACTurk/FACTors veri şeması, MNN iddia eşleme (0.86 eşiği, %79 kesinlik), BERTurk NER, Ateşman okunabilirlik — Türkiye'de doğrulama/medya araştırmaları için **yeniden kullanılabilir boru hattı** (kod ve 25 aktör listesi makaledeki bağlantıda). 
- **Uyarı:** tek yazarlı ve kuruluş sayısı çok az; **nedensel** değil betimsel; DMM tarihleri yok. Türkiye'de "DMM'nin gündemi şudur" iddiaları için sağlam, "DMM şu yüzden şunu yapıyor" için **yetersiz**.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/dezenformasyon.md|Dezenformasyon]]
- [[concepts/media-literacy-fact-checking.md|Media Literacy and Fact-Checking (Medya Okuryazarlığı ve Doğrulama)]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]
- [[entities/enes-altuncu.md|Enes Altuncu]]
- [[concepts/turkiye-dogrulama-ekosistemi.md|Türkiye Doğrulama Ekosistemi (IFCN / Non-IFCN / DMM)]]

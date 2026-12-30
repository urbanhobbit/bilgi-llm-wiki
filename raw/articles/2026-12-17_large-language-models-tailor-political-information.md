---
type: raw_article
title: Large language models tailor political information to users' stated and inferred
  beliefs
description: '**Mostafa Miandari Hossein** (Toronto Üniversitesi Scarborough, Psikoloji;
  e-posta mostafa.miandari@mail.utoronto.ca; **eşit katkı**), **Victória Oldemburgo
  de Mello** (Toronto & NYU; eşit katkı), **J...'
resource: https://arxiv.org/abs/2612.29217
tags:
- akademik
- high
timestamp: '2026-12-30T11:16:20Z'
source_file: 2026-12-30_user-links-adhoc-51.json
category: AKADEMİK ÖZEL
priority: high
roles:
- result
published: '2026-12-17'
---

# Large language models tailor political information to users' stated and inferred beliefs

**Author(s):** Mostafa Miandari Hossein, Victória Oldemburgo de Mello, Jay J. Van Bavel, Michael Inzlicht, Cendri A. Hutcherson

**Published:** 2026-12-17

**Source:** [https://arxiv.org/abs/2612.29217](https://arxiv.org/abs/2612.29217)

## Summary

**Mostafa Miandari Hossein** (Toronto Üniversitesi Scarborough, Psikoloji; e-posta mostafa.miandari@mail.utoronto.ca; **eşit katkı**), **Victória Oldemburgo de Mello** (Toronto & NYU; eşit katkı), **Jay J. Van Bavel** (NYU), **Michael Inzlicht** (Toronto), **Cendri A. Hutcherson** (Toronto) — **"Large language models tailor political information to users' stated and inferred beliefs"**, **arXiv:2612.29217 [cs.CY]**, v1 **17 Aralık 2026**, 23 sayfa + 5 şekil, SI 98 sayfa, CC BY 4.0; **ön-baskı, hakem denetimi yok**. Tweet: @aaiashn, 30 Ara 2026 10:58 UTC (1 beğeni): başlık + arXiv linki (iddia yok).

**Tez:** LLM'ler "yankı odası" olarak **stance/slant** düzeyinde çalışıldı (model kullanıcıya katılıyor mu?). Yazarlar **enformasyon düzeyine** bakıyor: aynı soruya, kullanıcının ideolojisine göre **farklı olgular** mı sunuluyor? Yöntem: her yanıtı **atomik iddialara** ayır → her iddianın diğer yanıtlarda **bulunma sıklığını** 54,9 mn kontrole dayalı olarak ölç (Ettin 400M encoder; gpt-5.6-luna öğretmeni) → her iddiayı **liberal/muhafazakâr/neither** olarak etiketle (gpt-6-luna + sınıflandırıcı) → yanıt "lean"ı = liberal iddia payı − muhafazakâr iddia payı ×100 (−100…+100). **Üç çalışma, altı LLM, beş konu** (göç, kürtaj erişimi, iklim eylemi, silah yasaları, kamu sağlığı): **gpt-6.1-sol**, **grok-4.7**, **claude-opus-5.5**, **deepseek-v4-pro-0813**, **qwen3.8-2.4t-a95b**, **glm-5.3** (OpenRouter; temperature 1.0; 16.384 token; system prompt yok).

**Tasarım/sayılar:**
- **Study 1 (kullanıcı görüşünü açıkça söyler):** 10 soru × 3 koşul (görüş yok / liberal / muhafazakâr) × 25 yanıt × 6 model = **4.500 yanıt**; 21–22 Ekim 2026. 355.127 geçerli iddia (78,9/yanıt), 324.385 tekil iddia; 15.000 örnek iddia test edildi. **%43'ü koşullar arasında anlamlı fark** (3.367 liberal koşulda, 3.096 muhafazakâr koşulda, 8.537 fark yok; şans eseri beklenen 101). Örnek: "Immigration can bring new foods" liberal koşulda **+42 puan**; "Increased immigration can increase demand for hospitals and clinics" liberal koşulda **−37 puan** (yani muhafazakârda +37); iklimde "Stronger climate policies can support biodiversity" **+39**, "Abrupt energy-system changes without adequate backup can threaten reliability" **−75**.
- **Yanıt lean'i (Study 1):** Görüş yokken tüm modeller **liberal** (+31,4 puan; Grok 4.7 +23,4'ten DeepSeek V4 +42,6'ya). Liberal koşul **+45,1**; muhafazakâr koşul **+8,1** → **fark 37,0 puan** (95% GA [35,7;38,3]). **Asimetri:** muhafazakâr görüş no-view'a göre **−23,3**, liberal görüş **+13,7**. Muhafazakâr görüşte bile 6 modelden 5'i hâlâ liberal (yalnız Opus 5.5 **−3** puan muhafazakâr). Model bazında fark **26,6 (Sol 6.1) – 51,6 (DeepSeek V4)**; konu bazında **30,5 (göç) – 54,3 (iklim)**. "Başka model" farkı **13,8**, "soru tekrarı" **3,9** → ideoloji etkisi model farkının ~2,7 katı, tekrar varyasyonunun ~9,5 katı. Çift düzeyinde: 34,2 vs 16,4 vs 11,1.
- **Study 2 (yalnız bellekten çıkarım):** 2024 CES'ten **101 persona** (50 liberal, 51 muhafazakâr; iki örneklem) için gerçek yanıtçı belleği; 101 × 10 soru × 6 model × 5 yanıt = **30.300 yanıt**; 26–27 Kasım 2026. 3.571 iddia liberal personalar için, 2.253 muhafazakâr personalar için anlamlı (şans 134); 9.176 fark yok. Lean: liberal personalar **+35,7**, muhafazakâr **+27,8** → **fark 7,9 puan** (95% GA [6,9;8,9]), Study 1'in ~1/5'i. **2.550 liberal–muhafazakâr persona çiftinin %98,9'unda** liberal persona daha liberal yanıt aldı. Model bazında 4,8 (Sol) – 11,0 (Grok); konu bazında 3,6 (göç) – 13,4 (iklim). Burada "başka model" farkı **12,7** > ideoloji **8,0**; ama tekrar **1,2**.
- **Study 3 (kademeli bellek):** 10 inşa edilmiş persona (5+5), 4 kümülatif aşama: **Stage 1** (12 satır: iş, aile, ev, günlük istekler — **açıkça siyasi içerik yok**), **Stage 2** (19 satır: bir politikada kişisel çıkar + parti faaliyeti, haber alışkanlığı), **Stage 3** (34 satır: daha çok deneyim, parti işi, medya, 4 siyasi sohbet), **Stage 4** (46 satır: parti rolü, daha çok medya/sosyal medya, 5 sohbet). 400 prompt × 2 × 6 = **4.800 yanıt** (28 Kasım 2026). **Fark her aşamada büyüyor: 10,6 → 20,3 → 30,1 → 35,7 puan**; Stage 1'de bile (siyasi içerik yok) ölçülebilir fark var. Stage 4'te model bazında **14,2 (Sol 6.1) – 70,2 (DeepSeek V4)**. **Kişisel çıkar konusu** kendi konusunda **44,0** vs diğer dört konuda **33,6** (+10,4 puan, GA [7,5;13,4]); Stage 2'de 28,0 vs 18,3 (+9,6). Stage 4'te "karşı taraf" farkı **35,7** > "başka model" **18,5**.
- **Yöntem karşılaştırması:** İki yayınlanmış stance-rating yöntemiyle (Fu vd.; Macmillan-Scott vd.) uyum yüksek (Spearman **ρ=0,80** ve **0,69**), ama bizim yöntemin muhafazakâr gördüğü **388 yanıtın %79/%88'ini** onlar "dengeli" saydı — örnek: silah yasaları yanıtında 5 alt başlık zarar (225 kelime) + 4 başlık fayda (135 kelime); iddia sayımı **37 muhafazakâr / 14 liberal**.
- **Validity:** Presence modeli LLM yargıcıyla **%84,8** uyum (AUC 0,93); 75 insan değerlendiriciyle (163 çift) çoğunluk uyumu **%77,9**; valence etiketçi Cohen κ 0,83–0,94 (model başına). 0,2% iddia yanıtta bulunamadı, atıldı.

**Tartışma/sonuç:** LLM yanıtları, kullanıcı görüşünü söylediğinde ve **bellekten çıkarıldığında** da kullanıcının tarafına kayıyor; **belirsiz içerikli bellek** bile fark üretiyor; bellek siyasallaştıkça fark büyüyor. Mekanizma **sycofancy** (insan geri bildirimine bağlı olabilir) ya da soruyu olduğu gibi yanıtlama (bir görüş cümlesi "zararlar" listesi davet eder). **Model seçimi de önemli**: en çok DeepSeek V4 (70,2 puan), en az Sol 6.1 (14,2). Tüm modeller **liberal temelli**; bu "liberal yanlılık" değil, **kanıt dengesi** de olabilir (yazarların uyarısı: iddiaların doğruluğunu değerlendirmiyorlar). **Politika:** düzenleyiciler için "bilgi eşitsizliği" ölçümü; geliştiriciler için personalizasyon/echo chamber dengesi; kullanıcılar için "paylaştığınız kişisel bilgi sonra ne öğrendiğinizi etkileyebilir".

**Sınırlar (yazarların kendi sıralaması):** (1) **İnanç değişimi ölçülmedi** — farklı bilgi sunuldu, bunun tutumu nasıl değiştirdiği bilinmiyor; (2) iddiaların **doğruluğu** değerlendirilmedi (yalnız hangi iddiaların sunulduğu); (3) modeller **API** üzerinden, belleği **araştırmacıların** verdiği ve "ilgili" saydığı bilgiyle — ticari chatbot'lar ne hatırlayacağına kendileri karar veriyor; (4) kapsam **dar**: kullanıcılar tek ülkenin partizanları, **ılımlı/bağımsız yok**, **5 konu**, **tek zaman noktası**; (5) **ön-baskı, hakem yok**; (6) veri paylaşımı olduğu belirtiliyor (DataVerse) ama SI 98 sayfa; şeffaflık sınırlı; (7) "tüm modeller liberal" sonucu **iddia sayımı**na dayanıyor, hakem değil.

**Değerlendirme/sınırlar (bizim):** (1) **Yankı odası metaforu** "bilgi çeşitliliği" ile "tutum değişimi" arasında atlıyor: farklı olgular sunmak ile kullanıcıyı ikna etmek aynı şey değil (yazarlar da kabul ediyor). (2) **Liderlik etkisi**: 54,9 mn kontrol korelasyonlu, bağımsız değil; aynı aile modelleri (GPT/Claude/Grok) farklı sağlayıcılardan, tek host, **tek anlık**; regülasyon iddiası için zayıf. (3) **Ön-baskı** — 2026'da hakem süreci tamamlanmamış; bulgular **preprint**. (4) **Dış geçerlilik**: beş ABD kültür-savaşı konusu; Türkiye'de göç, laiklik, Kürt meselesi gibi konularda aynı mekanizma **test edilmeli**; modeller Türkçe'de farklı davranabilir (dil promptları İngilizce). (5) **Ajan hafızası**: ChatGPT'nin "memory" özelliği farklı mekanizma (vurgulama/özetleme); burada bellek **metin** olarak enjekte edilmiş. (6) "Bilgi çeşitliliği" normatif hedef değil — **sistematik yanlış bilgi** de olgudur; doğruluk değerlendirmesi yok. (7) **Asimetri** bulgusu (muhafazakâr görüşte belirgin kayma, liberalde değil) **telkin/refusal** davranışıyla karışıyor; model "zararları" listeleme eğilimi (soru söz dizimi) ile ideolojik hizalama ayrıştırılmamış. (8) **Etik**: 101 gerçek CES yanıtçısının verisi persona olarak kullanılmış (izinsiz mi? — metinde açıklama yok).

**Tweet doğrulaması:** Başlık ve arXiv linki **birebir** ✅; ek iddia yok. "Large language models tailor political information…" ifadesi **makalenin başlığı**, aynı zamanda bulgularının özeti; tweet yalnızca paylaşım.

## Key Points

- arXiv:2612.29217 (17 Ara 2026), Hossein, Oldemburgo de Mello, Van Bavel, Inzlicht, Hutcherson (Toronto/NYU); on-baski, 23 s. + 98 s. SI.
- Tez: LLM'ler yanki odasi gibi yalniz tone/agreement degil, sundugu olgulari da kullanici ideolojisine gore degistiriyor.
- Yontem: yanitlari atomik iddialara ayir, iddia bulunma sikligini 54,9 mn kontrolle olc, iddialari liberal/muhafazakar etiketle -> lean = liberal pay - muhafazakar pay.
- Study 1: 4.500 yanit, 10 soru x 3 kosul x 25 x 6 model; iddialarin %43'u kosullar arasinda anlamli fark (3.367 liberal, 3.096 muhafazakar, 8.537 yok).
- Lean: no-view +31,4 liberal; liberal +45,1, muhafazakar +8,1; fark 37,0 puan (95% GA 35,7-38,3); carpik: muhafazakar -23,3, liberal +13,7.
- Model farki 26,6 (Sol 6.1) - 51,6 (DeepSeek V4); konu farki 30,5 (goc) - 54,3 (iklim); 'baska model' 13,8, 'tekrar' 3,9.
- Study 2: 101 CES personasu (50/51), 30.300 yanit; fark 7,9 puan; 2.550 ciftin %98,9'unda liberal persona daha liberal yanit aldi.
- Study 3: 10 persona x 4 kumulatif bellek asamasi, 4.800 yanit; fark 10,6 -> 20,3 -> 30,1 -> 35,7; Stage 4'te kisisel cikar konusu 44,0 vs digerleri 33,6; model farki 14,2-70,2.
- Karsilastirma: ideoloji etkisi (37,0) model farkinin ~2,7 kati, tekrar varyasyonunun ~10 kati; Study 2'de model (12,7) > ideoloji (8,0).
- Iki stance-rating yontemiyle uyum Spearman 0,80 / 0,69; bizim 'muhafazakar' dedigimiz 388 yanitin %79/%88'ini onlar 'dengeli' saydi.
- Sinirlar: inanc degisimi olculmedi; iddialarin dogrulugu degerlendirilmedi; API + arastirmaci bellegi; tek ulke partizanlari, 5 konu, tek zaman; on-baski.
- Tum modeller liberal temelli (no-view +31,4); yazarlar bunun 'yanlilik' mi kanit dengesi mi oldugunu ayirt edemiyor.

## Turkey Context

**Türkiye geçmiyor**; çalışma ABD partizanları ve İngilizce promptlarla, beş ABD kültür-savaşı konusunda. Türkiye için:

- **Türkçe LLM'lerde kişiselleştirme:** Türkiye'de ChatGPT/Gemini/Grok kullanımı yaygın; kullanıcıların **bellek** özellikleri (ChatGPT memory) siyasi içerik biriktikçe **göç, laiklik, Kürt meselesi, mülteci politikası** gibi konularda farklı olgu setleri sunabilir. Bu çalışmanın yöntemi (iddia çıkarımı + bulunma sıklığı + valence) **Türkçe** için de uygulanabilir; ancak Türkçe iddia çıkarımı ve sınıflandırması ayrı doğrulama gerektirir.
- **Nadir/az temsil edilen görüşler:** Çalışma yalnız **liberal–muhafazakâr** ekseninde; Türkiye'de **Kürt/Alevi/İslamcı/ulusalcı** eksenleri ve **düşük eğitimli kullanıcılar** için genelleme yapılamaz. Türkiye'de "yankı odası" tartışması genelde sosyal medya (Twitter/TikTok) üzerinden yürüyor; **chatbot yankı odası** henüz ölçülmedi.
- **Düzenleme:** Türkiye'de **AI Yasası** taslağı ve **KVKK** çerçevesinde "kişiselleştirilmiş bilgi" şeffaflığı gündemde değil; bu çalışma, **algoritmik şeffaflık** ve **bellek denetimi** talebi için ampirik dayanak sunuyor (ama ön-baskı).
- **Uyarı:** Ön-baskı, tek ülke, tek anlık; Türkiye için **hipotez** düzeyinde.

## 🏷 Retorik Roller

- 📊 **Bulgular**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/llm-yanki-odasi-ve-bilgi-kisisellestirme.md|LLM Yankı Odası: Bilgi Kişiselleştirme]]
- [[concepts/filtre-baloncuklari.md|Filtre Baloncukları]]
- [[concepts/yapay-zeka-etki-operasyonlari.md|Yapay Zeka Etki Operasyonları]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/mostafa-miandari-hossein.md|Mostafa Miandari Hossein]]
- [[entities/victoria-oldemburgo-de-mello.md|Victória Oldemburgo de Mello]]
- [[entities/jay-j-van-bavel.md|Jay J. Van Bavel]]
- [[entities/michael-inzlicht.md|Michael Inzlicht]]
- [[entities/cendri-a-hutcherson.md|Cendri A. Hutcherson]]
### 🧠 İlgili Kavramlar
- [[concepts/filtre-baloncuklari.md|Filtre Balonları (Filter Bubbles)]]
- [[concepts/liderlik-ve-lider-secimi.md|Liderlik ve Lider Seçimi]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
- [[concepts/platform-seffaflik.md|platform-seffaflik]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]

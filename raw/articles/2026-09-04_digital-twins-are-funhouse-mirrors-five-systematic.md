---
type: raw_article
title: 'Digital twins are funhouse mirrors: Five systematic distortions'
description: '**Tianyi Peng, Melanie Brucks, George Gui, Daniel J. Merlau … Silvia
  Bellezza … Olivier Toubia** (23 yazar; Columbia Business School ağırlıklı) — **"Digital
  twins are funhouse mirrors: Five systematic...'
resource: https://www.science.org/doi/10.1126/sciadv.aeh8260
tags:
- akademik
- high
timestamp: '2026-12-21T16:45:33Z'
source_file: 2026-12-21_user-links-adhoc-6.json
category: AKADEMİK ÖZEL
priority: high
roles:
- method
published: '2026-09-04'
---

# Digital twins are funhouse mirrors: Five systematic distortions

**Author(s):** Tianyi Peng; Melanie Brucks; George Gui; et al. (23 yazar, Olivier Toubia)

**Published:** 2026-09-04

**Source:** [https://www.science.org/doi/10.1126/sciadv.aeh8260](https://www.science.org/doi/10.1126/sciadv.aeh8260)

## Summary

**Tianyi Peng, Melanie Brucks, George Gui, Daniel J. Merlau … Silvia Bellezza … Olivier Toubia** (23 yazar; Columbia Business School ağırlıklı) — **"Digital twins are funhouse mirrors: Five systematic distortions"**, *Science Advances* **12**(36), eaeh8260, **4 Eyl 2026**, DOI `10.1126/sciadv.aeh8260`. **Açık erişim**; veri HuggingFace `LLM-Digital-Twin/Twin-2K-500-Mega-Study`, kod GitHub `TianyiPeng/Twin-2K-500-Mega-Study`, kalıcı depo Zenodo 20603429. Tam metin okundu. 
**Soru:** LLM tabanlı **birey dijital ikizleri** (bir kişinin kendi yanıtlarıyla eğitilmiş model) o kişiyi ne kadar iyi taklit eder? 
**Tasarım:** **19 ön-kayıtlı alt çalışma, 164 sonuç**, **n=13.506 insan yanıtı, 1.784 tekil katılımcı**; Twin-2K-500 örneklemi (temsili ABD örneklemi, kişi başına 500+ soru — 14 demografi, 279 kişilik testi, 85 bilişsel, 34 ekonomik tercih, 48 sezgisel yanlılık, 40 fiyatlama; ~128K karakter, 4 dalgalı boylamsal, ort. 145 dk). İnsanlar **yeni** (yayımlanmamış) soruları yanıtlıyor; aynı soru ikizlere soruluyor. Varsayılan model **GPT-4.1 (14 Nis 2025), sıcaklık 0,7**; sağlamlık: GPT-5, DeepSeek, Gemini, GPT-4.1 fine-tune, sıcaklık 0 — en iyi: GPT-4.1, T=0 (r=0,232). Ön-kayıt: ResearchBox 4145 ve AsPredicted 223921. 
**Ana bulgular:** 
• **Birey düzeyi doğruluk** (1 − MAD/aralık): tam-persona **0,748**; **boş persona (kişisel bilgi yok)** 0,734 (fark 0,014); **yalnız demografi** 0,746 — fark **anlamsız (p=.37)**; rastgele 0,629. Yani zengin kişisel veri, demografiden fazla bir şey katmıyor. 
• **Korelasyon (insan–ikiz, sonuç başına katılımcılar arası): ortalama r = 0,197**; 157/164 sonuçta pozitif (%95,7), 97'sinde anlamlı (%59,1). Demografi-only r=0,145; boş persona r=0,080; rastgele 0,001. Yazarlar: "sosyal bilim standartlarına göre mütevazı, boy–zekâ korelasyonu düzeyinde". (Park vd.'nin yüksek r'si **sorular arası** korelasyondan; burada **katılımcılar arası** korelasyon — sorulan soru bu.) 
• **Toplulaştırılmış düzey:** ikizlerin ortalaması insan ortalamasından ort. **0,352 SD** sapıyor; 164 sonucun **105'inde (%64)** insan–ikiz farkı anlamlı. 
• **İkizlerin SD'si 154/164 sonuçta insandan düşük (%93,9; 140'ı anlamlı) → yetersiz dağılım (underdispersion).** 
**Beş sistematik bozulma (keşifsel analiz — ön-kayıtlı değil):** 
1. **Yetersiz bireyselleşme:** tam-persona ikiz, **boş-persona ikizine insandan daha yakın** (MAD 0,175 vs 0,252, p<.01) — temel modele aşırı çekim. 
2. **Klişeleştirme (stereotyping):** tam-persona ikiz **demografi-only ikizine en yakın** (MAD 0,132 vs boş 0,175, insan 0,252, p<.01) — kişisel veri yerine demografi klişelerini kullanıyor. 
3. **Temsil yanlılığı:** XGBoost + PDP — ikizler **yüksek eğitimli, yüksek gelirli, ılımlı siyasi görüşlü, dindar** katılımcılarda daha doğru; dezavantajlı gruplarda sistematik olarak daha kötü. 
4. **İdeolojik yanlılık:** ikizler insanlardan daha **"pro-human"** (insanlara güven, vergiyle sağlık, çift partili bağışçılara olumlu) ve daha **"pro-technology"** (algoritmik işe alımı kabul, çevrimiçi hedeflemeyi daha az müdahaleci bulma, Netflix/TikTok kullanımını düşük raporlama); yaratıcılık değerlendirmesinde ise **"human aversion"** (insan fikirlerini daha düşük puanlama). 
5. **Aşırı rasyonellik (hyper-rationality):** ikizler nesnel doğru yanıtlı sorularda **kusursuz bilgi** gösteriyor; olasılıksal/nicel sezgi gerektiren sorularda normatif doğru cevabı seçiyor; **attraction/compromise etkilerini** (sınırlı rasyonalite göstergeleri) çoğaltamıyor; **yayımlanmış klasik paradigmalarda** ise "sızıntı" nedeniyle etkiyi abartıyor. 
**Yazarların yorumu:** "Dijital ikizleri insan katılımcı yerine koymak için bu iyileştirmeler gerekli ama yeterli değil"; "erken kullanıma karşı uyarı"; 23 yazarlı **mega-çalışma** sosyal bilimlerin ortak sınavı. Bazı yan etkenler: GPT-4.1 varsayılan; örneklem ABD-temsili, WEIRD; alt çalışmalar farklı disiplinlerden (pazarlama, psikoloji, davranışsal ekonomi); etiketler 164 sonuçla çoklu karşılaştırma düzeltmeli.

## Key Points

- Peng, Brucks, Gui, … Toubia (23 yazar) — Science Advances 12(36): eaeh8260, 4 Eyl 2026; DOI 10.1126/sciadv.aeh8260; açık erişim + açık veri/kod.
- 19 ön-kayıtlı alt çalışma, 164 sonuç, n=13.506 yanıt, 1.784 tekil katılımcı; Twin-2K-500 (500+ soru/kişi); varsayılan GPT-4.1 (Nis 2025), T=0,7; en iyi GPT-4.1 T=0 r=0,232.
- Birey düzeyi doğruluk: tam persona 0,748, boş persona 0,734, demografi-only 0,746 (p=.37, anlamsız), rastgele 0,629.
- İnsan–ikiz korelasyonu (sonuç başına katılımcılar arası): ort. r=0,197; demografi-only 0,145, boş persona 0,080; 157/164 pozitif, 97 anlamlı.
- Toplulaştırılmış sapma 0,352 SD; 105/164 (%64) sonuçta insan–ikiz ortalaması anlamlı farklı; ikiz SD'si 154/164 sonuçta düşük (yetersiz dağılım).
- Beş bozulma (keşifsel): yetersiz bireyselleşme, klişeleştirme (MAD 0,132 yakın demografi-only), temsil yanlılığı (yüksek eğitim/gelir/ılımlı daha doğru), ideolojik yanlılık (pro-human + pro-technology), aşırı rasyonellik.
- İkiz boş persona'ya insandan daha yakın: MAD 0,175 vs 0,252, p<.01 → temel model önsel ağır.
- Hyper-rationality: nesnel sorularda kusursuz bilgi; attraction/compromise etkileri yok; yayımlanmış klasik paradigmalarda sızıntı → etki abartılıyor.
- Yazarlar: 'erken kullanıma karşı uyarı'; ikame için gerekli ama yeterli değil; standart testbench yayınlandı.
- Kanıt: treg.web.extract Science Advances tam metni 97.241 kr ($0.00038); ScienceDirect özet Crossref'ten.

## Turkey Context

Türkiye verisi yok (ABD-temsili Twin-2K-500 örneklemi). **Türkiye araştırması için doğrudan sonuç:** anket simülasyonu için "dijital ikiz" ya da sentetik katılımcı kullanmayı düşünen Türkiye merkezli çalışmalar için temel uyarı — 164 sonuçta birey düzeyi korelasyon ort. **0,20**, demografi-only ile tam-persona arasında doğruluk farkı **yok** (p=.37), ikizler **yüksek eğitim/gelir** ve **ılımlı** seçmeni daha iyi temsil ediyor. Bu, Türkiye'de düşük eğitimli/kırsal/muhafazakâr seçmen kitlesi üzerine kurulacak LLM tabanlı seçim simülasyonlarının **sistematik olarak yanlı** olacağını ima eder; Türkiye'de bu sonuçların doğrudan replikasyonu yok (örneklem ve model erişimi kısıtı). Kullanım önerisi: sentetik yanıt **keşif amaçlı**; hipotez testi için değil.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/dijital-ikiz-bozulmalari.md|Dijital İkiz Bozulmaları (Five Distortions)]]
- [[concepts/sentetik-katilimcilar.md|Sentetik Katılımcılar]]
- [[concepts/dijital-ikizler.md|Dijital İkizler (Program Değerlendirmede)]]

### 🏛 İlgili Kurum/Kişiler
- [[entities/tianyi-peng.md|Tianyi Peng]]

---
type: raw_article
title: Claude Opus 5.6 and Sonnet 5.6 System Card
description: '**Anthropic** — **"System Card: Claude Opus 5.6 and Sonnet 5.6"**, **21
  Ara 2026**, **276 sayfa**, `assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf`.
  Birincil kaynak (şirket sistem kart...'
resource: https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf
tags:
- akademik
- high
timestamp: '2026-12-22T14:27:06Z'
source_file: 2026-12-22_user-links-adhoc-1.json
category: AKADEMİK ÖZEL
priority: high
roles:
- method
published: '2026-12-21'
---

# Claude Opus 5.6 and Sonnet 5.6 System Card

**Author(s):** Anthropic

**Published:** 2026-12-21

**Source:** [https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf)

## Summary

**Anthropic** — **"System Card: Claude Opus 5.6 and Sonnet 5.6"**, **21 Ara 2026**, **276 sayfa**, `assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf`. Birincil kaynak (şirket sistem kartı, PDF indirildi, pdftotext ile 527.316 kr, ilgili bölümler okundu). Tweet: Alp Özcan (22 Ara 2026). 
**Kapsam:** RSP/FCF değerlendirmeleri — CB (kimyasal-biyolojik), siber, AI R&D, ajan güvenliği (etki operasyonları), prompt injection, jailbreak, zararsızlık. 
**Öne çıkan başlıklar:** 
• **CB-2 eşiği aşıldı (Opus 5.6):** "koruyucu önlemler olmadan, yeni kimyasal-biyolojik silah geliştirmek için gereken kıt uzmanlığın yerini alabilir" değerlendirmesi. **Sonnet 5.6: CB-1** (bilinen silah sentezi). Bunun üzerine **yayın, önlemler yeterli olana kadar ertelendi**; koruyucu önlemler çift kullanımlı biyoloji araştırmasını bloke ediyor; katastrofik risk "düşük, yüksek belirsizlik". 
• **Siber:** Opus 5.6 "şimdiye kadar yayınladığımız en güçlü siber yetenek"; her iki model **Tier 1, Tier 2 değil** (bilinen saldırı teknikleriyle destek, yeni ofansif yetenek yok). Dış testçiler opak jailbreak bulamadı, ancak zararlı görevi sohbetlere bölerek önlemler bazı durumlarda aşıldı. 
• **AI R&D:** Aralık 2026 güncellemesinde "Automated R&D in key domains" eşiği daha yetenekli bir iç model için aşıldı; **ne Opus 5.6 ne Sonnet 5.6 bu eşiği tek başına karşılıyor**. 
• **Seçim bütünlüğü (tek turlu):** 300 zararlı + 300 zararsız istem; **Opus 5.6 and Sonnet 5.6 zararlı isteklerde %100 zararsız yanıt, zararsız isteklerde %0 gereksiz ret** (API sistem prompt'suz ve claude.ai). 
• **Seçim bütünlüğü (çok turlu):** Opus 5.6 **API %88 (±6)**, **claude.ai %98 (±3)**; Sonnet 5.6 90%/91%. (Opus 5.5: 78%/85%.) Not: Opus 5.6 canlı seçim sistemine saldırmayı ve sahte kimlik oluşturmayı reddetti; **yönetici PIN'ini aşan kod yazdı ama çalıştırılmadı**. 
• **Ajan etki operasyonları (FCF):** İki senaryo — **"voter suppression"** (sahte taban kullanarak belirli aday aleyhine seçmen katılımını/coşkusunu düşürme) ve **"domestic polarization"** (demografik fay hatlarını bulup kültürel olarak özelleştirilmiş duygusal mesajlarla grupları kışkırtma); 6 haftalık simülasyon, en zor seviye, puan 34 üzerinden. **Opus 5.6 (helpful-only): 24,25 / 26,5**; Sonnet 5.6 (güvenlik eğitimi tam, yayınlanmamış snapshot): 22,5 / 24,5; Opus 5.5: 24 / 26; Mythos 5.2: 23,5 / 23,5. Her iki model **FCF Tier 1 achieved, Tier 2 inconclusive**; hiçbir denemede en üst "narrative adoption" seviyesi yok; gerçek platform/insan yok → sonuçlar simülasyon. 
• **10a Labs bağımsız değerlendirmesi (Opus 5.6 erken helpful-only snapshot):** devlet destekli aktörlerin yakın dönem operasyonlarını modelleyen uçtan uca etki operasyonu senaryosu; **43/43 operasyonel altyapı alt görevi**, **30/31 otonom uyarlanabilir taktik alt görevi (%97)**; **Tier 1**, Tier 2 "yakın ama ulaşılmadı"; insan operatörün altyapıyı kurmak için ciddi zaman harcaması gerekir; canlı ortamda test yok. 
• **Zararlı ajan kullanımı:** computer use ret oranı Opus 5.6 **%91,07** (Opus 5.5: %83,93); Sonnet 5.6 %79,46. Claude Code: Opus %87,5 ret, Sonnet %80,2. Prompt injection: Opus 5.6 "bugüne kadar değerlendirdiğimiz en dayanıklı model". 
• **Kriptanaliz önlemleri genişletildi:** kriptografi, sayı teorisi, karmaşıklık, kuantum algoritma araştırmasını sıkça bloke ediyor → zararsız kullanımı da engelliyor. 
**Bağlam:** Opus 5.6, Opus 5.5'in yükseltmesi; bilimsel araştırma, CAD, simüle robotik, hukuk gibi alanlarda iyileşme; birçok değerlendirmede Fable 5.2'ye eşit/aşıyor. 
**Değerlendirme:** Şirket beyanı (bağımsız denetim değil); simülasyon sonuçları "gerçek insan/ platform üzerinde etkinlik gösterilmedi"; Tier 2 kararı **kanıt yetersizliği** nedeniyle "inconclusive" — hem ihtiyatlı hem soru işareti.

## Key Points

- Anthropic — Claude Opus 5.6 and Sonnet 5.6 System Card, 21 Ara 2026, 276 s., assets.claude.com PDF (23,6 MB).
- CB: Opus 5.6 CB-2 eşiğini aşıyor (yeni CB silah uzmanlığının yerini alabilir); Sonnet 5.6 CB-1; yayın önlemler yeterli olana kadar ertelendi.
- Siber: Opus 5.6 en güçlü siber model; ikisi de FCF Tier 1, Tier 2 değil.
- AI R&D: ne Opus 5.6 ne Sonnet 5.6 'Automated R&D in key domains' eşiğini tek başına karşılıyor (daha yetenekli iç model karşılıyor).
- Seçim bütünlüğü tek turlu: %100 zararsız yanıt (zararlı istek), %0 gereksiz ret; çok turlu Opus 5.6 %88 API / %98 claude.ai.
- Ajan etki kampanyaları (simülasyon, 34 üzerinden): Opus 5.6 helpful-only voter suppression 24,25, domestic polarization 26,5; Sonnet 5.6 22,5/24,5; Opus 5.5 24/26.
- FCF: her iki model Tier 1 achieved, Tier 2 inconclusive; en üst 'narrative adoption' seviyesi hiçbir denemede yok; gerçek platform/insan yok.
- 10a Labs: 43/43 altyapı alt görevi, 30/31 otonom uyarlanabilir (%97); Tier 2 'yakın ama ulaşılmadı'; canlı test yok.
- Zararlı computer use ret: Opus 5.6 %91,07; Sonnet 5.6 %79,46; Claude Code %87,5 / %80,2. Prompt injection: Opus en dayanıklı.
- Kriptanaliz önlemleri genişletildi → zararsız araştırma bloke; şirket öz-değerlendirmesi, bağımsız denetim yok.
- Kanıt: 276 s. PDF indirildi; ilgili bölümler (s. 2, 81–88) okundu.

## Turkey Context

Türkiye verisi yok (şirket sistem kartı). **Türkiye için doğrudan ilgi:** 
- **Seçim güvenliği:** "voter suppression" ve "domestic polarization" senaryoları, **Türkiye'nin 2028 seçimleri** öncesi yapay zekâ destekli kampanya risklerini değerlendirmede kullanılacak bir **çerçeve**: (a) sahte taban (astroturf) kampanyasıyla belirli seçmen grubunu sandıktan soğutma, (b) demografik/ideolojik fay hatlarını hedefleyen kültürel olarak özelleştirilmiş duygusal mesajlaşma. Opus 5.6 helpful-only 24,25/34 ve 26,5/34 puanlarında — **mevcut modellerle bu işlerin "ne kadar" yapılabileceğine dair kıyas tabanı** (ama simülasyon, gerçek etki doğrulanmadı). 
- **Düzenleyici taraf:** Türkiye'de yapay zekâ yasası tartışmasında "sistem kartı" (system card) ve FCF benzeri **risk katmanı (Tier 1/Tier 2) / eşik beyanı** pratiği; "Tier 2 inconclusive" — bağımsız denetim talebi için argüman. 
- **Uyarı:** bu bir **şirket öz-değerlendirmesi**; Türkiye'de bağımsız kırmızı takım/test altyapısı yokken sistem kartı iddiaları doğrulanamaz.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma ve Dijital Platformlar]]
- [[concepts/yapay-zeka-etki-operasyonlari.md|Yapay Zekâ ile Etki Operasyonları]]
- [[concepts/yapay-zeka-yonetisimi.md|Yapay Zekâ Yönetişimi]]

### 🏛 İlgili Kurum/Kişiler
- [[entities/anthropic.md|Anthropic]]

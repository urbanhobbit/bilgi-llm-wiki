---
type: concept
title: "Algoritmik Amplifikasyon ve Partizan Maruziyet Yanlılığı"
description: "Öneri algoritmalarının belirli bir partiyi kayırması (bias) ile partiden bağımsız sıralamanın arz ve talebi ödüllendirmesi (amplification) ayrımı; TikTok AfD vakası, denetim ve panel sabit etkiler tasarımı (Tjaden vd. 2026)."
tags:
- kavram
- tiktok
- algoritmik-yanlilik
- amplifikasyon
- algoritma-denetimi
- sosyal-medya
- secim
timestamp: '2026-12-26T05:25:00Z'
created: 2026-12-26
updated: 2026-12-26
sources:
- raw/articles/2026-12-22_pushed-or-popular-explaining-far-right-partisan-ex.md
related:
- platform-seffaflik
- yapay-zeka-etki-operasyonlari
confidence: medium
---
# Algoritmik Amplifikasyon ve Partizan Maruziyet Yanlılığı

**Kaynak:** Tjaden vd. (2026), SocArXiv `10.31235/osf.io/3rt4e_v1` — TikTok, Almanya 2025 ve 2026 verisi; hakemli değil.

## Ayrım

- **Amplifikasyon:** sıralama algoritması partiden bağımsız olarak yüksek etkileşim getiren özellikleri ödüllendirir; bu özellik bir partide daha yaygınsa o parti daha çok görünür (Huszár vd. 2022).
- **Yanlılık (bias):** arz, talep ve bireysel davranış kontrol edildikten sonra kalan parti etkisi. Ancak bu kaldıysa yanlılık makul sayılır.
- Model: maruziyet = f(arz, talep, bireysel davranış) + algoritma.

## Bulgular (Almanya, AfD)

- **Çalışma 1 (denetim, 2025):** 128.632 gönderi, 2.183 hesap, 59 partizan olmayan bot. Gönderi düzeyinde parti farkı yok (AfD referans %0,48; tüm p ≥ .41). Hesap düzeyinde AfD %16,5, rakipler 6,6–12,7 puan altında; tam kontrolden sonra farklar kayboluyor (tüm p > .11).
- **Aracılar:** ortalama beğeni %87, takipçi %83, viralite %83, toplam gönderi %75, negatif duygu/öfke %73, konular %62–70.
- **Çalışma 2 (panel, 2026):** 28.341 gönderi, 1.258 hesap, 794.975 gönderi-günü. Etkileşim getirisi tüm partilerde eşit (p = .26–.88). Eşit etkileşimde AfD 2–30. gün −%3,1 (anlamsız), 1. gün −%16,5; CDU 1. gün +%33.
- **Sonuç:** H1–H3 desteklenmiyor; kanıt amplifikasyonla uyumlu. Öfke/negatiflik ve göç gibi konuları ödüllendiren yapı AfD'nin iletişimini kazandırıyor.

## Sınırlar

Tek zamanlı denetim; ilk okuma ortalama 13,7 saat sonra; botlar ortalama kullanıcıyı temsil etmiyor; 2025–2026 arası algoritma değişmiş olabilir; izleme süresi/tamamlama yok; bot kaynaklı etkileşim ayrılamıyor; yanlılığın başka biçimleri test edilmiyor.

## İlgili Makaleler

- [[raw/articles/2026-12-22_pushed-or-popular-explaining-far-right-partisan-ex.md|Tjaden vd. (2026) — Pushed or Popular?]]

## İlgili

- [[concepts/platform-seffaflik.md|Platform Şeffaflık]]
- [[concepts/yapay-zeka-etki-operasyonlari.md|Yapay Zeka Etki Operasyonları]]
- [[entities/jasper-tjaden.md|Jasper Tjaden]]
- [[entities/matthias-revers.md|Matthias Revers]]
- [[entities/ulrich-kohler.md|Ulrich Kohler]]
- [[entities/potsdam-social-media-monitor.md|Potsdam Social Media Monitor]]

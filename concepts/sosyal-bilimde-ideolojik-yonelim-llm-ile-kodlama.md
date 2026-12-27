---
type: concept
title: "Sosyal Bilimde İdeolojik Yönelim ve LLM ile Kodlama (1960–2024)"
description: "600 bin İngilizce sosyal bilim özetinin sabit 2025 ABD sol-sağ çerçevesiyle GPT-4o ile kodlanması: yüzde 90'ın sola eğilimi, 1990 sonrası tüm disiplinlerde sola kayma, sola kayma ile homojenlik arasındaki ilişki ve kompozisyon etkisi (Manzi 2026)."
tags:
- kavram
- ideolojik-yanlilik
- akademi
- sosyal-bilimler
- llm-siniflandirma
- metin-siniflandirma
- abd-siyaseti
timestamp: '2026-12-27T11:25:00Z'
created: 2026-12-27
updated: 2026-12-27
sources:
- raw/articles/2026-03-16_the-ideological-orientation-of-academic-social-sci.md
related:
- olcum-araclari
- llm-zero-shot-siniflandirma-guvenilirligi
confidence: medium
---
# Sosyal Bilimde İdeolojik Yönelim (1960–2024)

**Kaynak:** Manzi (2026), *Theory and Society* 55(2):25, DOI `10.1007/s11186-026-09690-2`, CC BY 4.0 — tek yazarlı ampirik çalışma.

## Tasarım

- **Veri:** OpenAlex (27 Şub 2025), 1960–2024, İngilizce özetli **599.194** makale; 11 sosyal bilim disiplini; 367 dergi.
- **Kodlama:** GPT-4o, 0–10 ölçeğinde, **sabit 2025 ABD çerçevesi** (0 aşırı sağ, 5 nötr, 10 aşırı sol); 5 soru (ilgililik, genel konum, içerik yönü, ekonomik konum, sosyokültürel konum).
- **Evren:** Q1'e göre siyasi olarak ilgili **180.311** özet (~%30). Güvenilirlik: Q1 κ=0,949; konum r=0,98 / ICC=0,98; çapa düşünce kuruluşu testi r=0,97.

## Beş bulgu

1. Siyasi ilgili makalelerin **≈%90'ı sola eğilimli**; tüm disiplinlerin ortalama konumu her yıl merkezin solunda (ekonomi 5,7 → toplumsal cinsiyet 7,6). Sağ (0–4) oranı: ekonomi %16, diğer disiplinler %0–6; aşırı sol (9–10) çok küçük azınlık. Sonuç, sağ-merkez içeriğin yokluğundan geliyor.
2. **1990–2024** tüm disiplinlerde sola hareket (p<0,05).
3. Politikaya yakın disiplinlerde (kriminoloji, ekonomi, siyaset bilimi, kamu yönetimi, halk sağlığı) 1970–1990 arasında sınırlı sağa merkezlenme; uzak disiplinlerde yok.
4. Sola kayma ile **ideolojik homojenlik** birlikte artıyor: ortalama–SS korelasyonu r = −0,84.
5. **Sosyokültürel** içerik ekonomik içerikten daha sol; fark 1960'larda %10–15 → 2020'lerde %25–30.

**Hızlanma:** 2010 civarı (psikoloji 2010, cinsiyet/antropoloji/etnik 2011–2014, ekonomi 2006; toplam 2010).
**Mundlak ayrıştırması:** sola gidişin %51–57'si disiplin kompozisyonu, %27–29'u disiplin içi yazarlar arası fark, %16–20'si aynı yazarın kariyer içi değişimi → mesleki öz-seçim modeline destek (Gross 2013).

## Yazarın uyarısı

Bu bulgular "ideolojik yanlılığın kesin kanıtı" değil; üretim mekanizması (konu salience'ı, editör/fon öncelikleri, alt alan büyümesi) test edilmiyor. Ölçüm yalnız özetle ve 2025 ABD çerçevesiyle sınırlı (tarihsel anakronizm riski); yalnız İngilizce; veri/betikler talep üzerine.

## İlgili Makaleler

- [[raw/articles/2026-03-16_the-ideological-orientation-of-academic-social-sci.md|Manzi (2026) — Ideological orientation of academic social science]]

## İlgili

- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
- [[concepts/llm-zero-shot-siniflandirma-guvenilirligi.md|LLM Zero-Shot Sınıflandırma Güvenilirliği]]
- [[entities/james-manzi.md|James Manzi]]

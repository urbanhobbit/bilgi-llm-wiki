---
type: concept
title: 'Sentetik Katılımcı Psikometrisi: 23 LLM Simülasyonu'
description: "LLM'lerle 82.800 'simüle öğrenci' CEI ölçeğinde gerçek 3.550 öğrenciye kıyasla: 19/23 modelde Heywood; MLR'de hiçbiri ölçüm değişmezliği sağlamıyor; sınıflandırıcı AUC .989–1.000; LLM varyansın %27'sini açıklıyor; 5 standart öneriliyor."
tags:
- kavram
- llm
- sentetik-katilimci
- psikometri
- olcum-degismezligi
- genellenebilirlik
- egitim
timestamp: '2026-12-24T03:40:00Z'
created: 2026-12-24
updated: 2026-12-24
sources:
- raw/articles/2026-12-18_simulated-students-real-standards-evaluating-surve.md
related:
- olcum-araclari
confidence: medium
---
# Sentetik Katılımcı Psikometrisi

**Kaynak:** Ze Wang (2026), arXiv 2612.37099, 97 s.

## Veri

- 23 LLM × 180 profil × 20 replike = 3.600 simüle öğrenci/LLM → **82.800**; 1.987.200 madde yanıtı.
- Gerçek: **3.550 öğrenci**, 207 sınıf, Missouri 2011; CEI 24 madde / 5 faktör.

## Bulgular

- **Ham yanıt:** tekil 24'lü vektör oranı insanlarda %99,6; LLM'lerde %10,8–%19,3.
- **WLSMV:** 19/23 LLM'de serbest Heywood; 13 LLM skaler değişmezlik; **MLR'de hiçbiri**.
- **Sınıflandırıcı:** gerçek öğrencilerden **AUC .989–1.000**.
- **Varyans:** LLM payı **%27** (öğrenci profili payının 3+ katı); 20 replike G=.66, D=.21.
- **Semantik benzerlik:** az katkı; 13 testten 1'i Holm sonrası anlamlı.
- **Fidelity uyumu:** Kendall **W=.41** (orta).

## Beş standart

1) Ham dağılım + tahmin uygunluğu; 2) replike kümelenmesi + çoklu LLM; 3) kovaryansı profil-içi/arası ayır; 4) faktöre saygılı permütasyonla semantik karışma testi; 5) tavan–taban çapalı fidelity + sıralama stabilitesi.

## İlgili

- [[entities/ze-wang.md|Ze Wang]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları]]

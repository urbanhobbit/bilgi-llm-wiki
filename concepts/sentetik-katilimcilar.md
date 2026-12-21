---
type: concept
title: 'Sentetik Katılımcılar (Synthetic Respondents)'
description: 'LLM''lerle anket yanıtı üreten "sanal katılımcılar": toplulaştırılmış düzeyde insan yanıtlarını taklit ediyor ama birey düzeyinde uyum zayıf. 58 çalışmalık kapsam derlemesi, yardımcı araç olarak kullanılmasını öneriyor, ikame olarak değil.'
tags:
- kavram
- anket
- sentetik-veri
- llm
- gecerlilik
timestamp: '2026-12-16T01:30:00Z'
created: 2026-12-16
updated: 2026-12-16
sources:
- raw/articles/2026-12-11_using-large-language-models-to-generate-synthetic-.md
related:
- sentetik-populasyonlar
- sentetik-agentlarin-psikometrik-gecerliligi
- toplam-simule-edilmis-anket-hatasi
- sosyal-istenirlik-yanliligi
confidence: medium
---

# Sentetik Katılımcılar

## Tanım

Anket araştırmasında, insan katılımcı yerine **LLM'in ürettiği yanıtlar**. Literatürde aynı şey için birçok ad var: *synthetic respondents*, *silicon sampling*, *virtual respondents*, *AI/LLM personas*, *algorithmic fidelity* — terminoloji dağınıklığı alanın kendisini zorlaştırıyor.

## 58 çalışmalık harita (Goyanes 2026)

| Alan | Çalışma |
|---|---|
| LLM'lerin insan yanıtlarını yeniden üretmesi | 15 |
| Demografik/siyasal grup temsili | 9 |
| Sentetik katılımcı tasarımı (persona, prompt) | 8 |
| Psikometrik ve istatistiksel özellikler | 11 |
| Belirli anket görevlerine uygulama | 12 |
| Yöntemsel/pratik/etik koşullar | 3 |

Arama: WoS All Databases, 2 Eylül 2026 → 3.057 kayıt → **58 çalışma** (PRISMA).

## Temel ayrım

**Toplulaştırılmış düzeyde uyum var, birey düzeyinde zayıf.** LLM'ler ortalama yanıtları ve dağılımları (siyasi tutum, tüketici tercihi, psikolojik ölçekler) makul biçimde yakalıyor; ancak bireysel yanıt düzeyine inildiğinde uyum düşüyor.

**Ve daha kritiği: iyi istatistiksel performans, doğru temsil anlamına gelmiyor.** Sonuçlar modele, prompt'a, popülasyona ve üretim prosedürüne göre değişiyor; insan verisiyle uyarlama (fine-tuning, persona bilgisi) genellikle iyileştiriyor ama **tutarlı değil**.

## Kültürlerarası temsil

Çin modeli Çin'i, ABD modeli ABD'yi sistematik olarak daha iyi temsil etmiyor. Performans **konuya ve sosyal gruba** göre değişiyor — "kendi ülkenin modeli kendi kamuoyunu daha iyi bilir" varsayımı veriyle desteklenmiyor.

## Kullanım önerisi

Kanıt, sentetik katılımcıların **yardımcı yöntemsel araç** olarak kullanılmasını destekliyor: anket ön testi, senaryo simülasyonu, veri çoğaltma. **İnsan katılımcıların genel ikamesi değil.** Asgari koşullar: insan verisiyle doğrulama, alt grup temsili ve heterojenliğin raporlanması, üretim prosedürünün şeffaflığı.

## Türkiye notu

Türkiye'de bu literatür neredeyse yok ama pratikte sentetik panel/panel benzeri üretim yaygınlaşıyor. Türkiye'de kamuoyu araştırması zaten temsil tartışmalarıyla (kotalar, telefonla anket, seçmen kütüğü) malul; sentetik katılımcı bunun üstüne doğrulanmamış bir katman ekler. Review'da Türkiye verisi yok.

Bkz. [[concepts/sentetik-populasyonlar.md|Sentetik Popülasyonlar]], [[concepts/sentetik-agentlarin-psikometrik-gecerliligi.md|Sentetik Agentların Psikometrik Geçerliliği]], [[concepts/toplam-simule-edilmis-anket-hatasi.md|Toplam Simüle Edilmiş Anket Hatası]].

## 2026-12-21 — Peng vd. (Science Advances): dijital ikizler "funhouse mirror" — beş sistematik bozulma

19 ön-kayıtlı alt çalışma, 164 sonuç, 1.784 katılımcı, GPT-4.1: birey düzeyi korelasyon **r ≈ 0,20**; tam-persona ile **demografi-only** ikiz arasında doğruluk farkı **yok** (0,748 vs 0,746, p=.37); ikizler boş-persona ikizine insandan daha yakın. Bozulmalar: yetersiz bireyselleşme, klişeleştirme, temsil yanlılığı, ideolojik yanlılık, aşırı rasyonellik. Ayrıntı: [[concepts/dijital-ikiz-bozulmalari.md|Dijital İkiz Bozulmaları]] · [[raw/articles/2026-09-04_digital-twins-are-funhouse-mirrors-five-systematic.md|makale sayfası]].

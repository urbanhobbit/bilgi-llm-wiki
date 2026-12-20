---
type: concept
title: 'Sorumlu Vibe Araştırma (Responsible Vibe Researching)'
description: 'Kodlama ajanlarına sosyal bilim araştırmasında ne kadar devredilebileceğini ve çıktısının nasıl kontrol edileceğini tanımlayan çerçeve — Zhang (2026): yapmayı devret, yargı vermeyi bırakma; 4 gereklilik.'
tags:
- kavram
- yontem
- yapay-zeka
- kodlama-ajanlari
- dogrulama
timestamp: '2026-12-20T13:25:00Z'
created: 2026-12-20
updated: 2026-12-20
sources:
- raw/articles/2026-12-11_responsible-vibe-researching-how-social-scientists.md
related:
- nitel-arastirmada-llm
- llm-destekli-anotasyon
confidence: medium
---
# Sorumlu Vibe Araştırma

**Kaynak:** Yongjun Zhang, *Responsible vibe researching: how social scientists should use coding agents* (SocArXiv, 11 Ara 2026, DOI 10.31235/osf.io/duw9h_v1).

**Formül:** *Delegate the doing, keep the judgement* — yapmayı ajan yapar, **neyin sorulduğu ve neyin iddia edildiği** araştırmacıda kalır.

## Dört gereklilik

| Gereklilik | Ne yapar | Neye kanıt |
|---|---|---|
| **Specification** | Araştırmacı soruyu, estimandı, iddiayı, ön-kaydı sabitler; plan ajanın düzenleyemeyeceği bir dosyada | iddia sahipli |
| **Containment** | Ajanın okuyabileceği / çalıştırabileceği / gönderebileceği şeylerin sınırı; veri raylarına göre dereceli | iddianın meşruluğu |
| **Recording** | Kaydı **ajan değil, harness** tutar; ajan log'u düzenleyemez | kontrol edilebilirlik |
| **Verification** | Bir iddiaya giren her çıktı, araştırmacının seçtiği **bağımsız, engelleyici** kontrolden geçer | iddianın sağlamlığı |

## Neden çıktıyı kontrol etmek yetmez

Ajanın çıktısı akıcı ve bütün görünür; 'yeniden hesaplayınca temiz çıkan' hatalar üretmesi ucuzdur. Bir ajan 40 spesifikasyon çalıştırıp yeniden üretilebilen birini raporlayabilir.

## Pratik kurallar

- İlk istemden önce okuma sınırını çiz
- Planı ajanın düzenleyemeyeceği dosyaya yaz; plan değişikliğini karar olarak kaydet
- Kodu incelemeye açık betik dosyalarında tut; sonuçları dondur
- Kontrolleri işi **durduran** hale getir; aşılan kontrolü yaz
- Son iddiaları **proje dışından** bir okuyucuya ver

## Kanıt penceresi

- %81 üretken AI kullandı; %20 haftalık kodlama ajanı (1.260 nicel sosyal bilimci, temsili değil)
- Ajan kullanıcıları %75 daha çok working paper (betimsel)
- 50 sık atıflı LLM bulgusunun %44'ü 14,7 ayda geçersizleşti

## İlgili

- [[concepts/nitel-arastirmada-llm.md|Nitel Araştırmada LLM]]
- [[concepts/llm-destekli-anotasyon.md|LLM Destekli Anotasyon]]
- [[entities/yongjun-zhang.md|Yongjun Zhang]]

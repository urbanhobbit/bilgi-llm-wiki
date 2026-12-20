---
type: raw_article
title: 'Responsible vibe researching: how social scientists should use coding agents'
description: '**Yongjun Zhang** (Stony Brook University, Sosyoloji + Institute for
  Advanced Computational Science) — **"Responsible vibe researching: how social scientists
  should use coding agents"**, **SocArXiv ön...'
resource: https://osf.io/preprints/socarxiv/duw9h_v1
tags:
- akademik
- medium
timestamp: '2026-12-20T13:24:31Z'
source_file: 2026-12-20_user-links-adhoc-5.json
category: AKADEMİK ÖZEL
priority: medium
roles:
- method
published: '2026-12-11'
---

# Responsible vibe researching: how social scientists should use coding agents

**Author(s):** Yongjun Zhang

**Published:** 2026-12-11

**Source:** [https://osf.io/preprints/socarxiv/duw9h_v1](https://osf.io/preprints/socarxiv/duw9h_v1)

## Summary

**Yongjun Zhang** (Stony Brook University, Sosyoloji + Institute for Advanced Computational Science) — **"Responsible vibe researching: how social scientists should use coding agents"**, **SocArXiv ön baskı, 11 Ara 2026**, 31 s., DOI `10.31235/osf.io/duw9h_v1` (OSF `duw9h_v1`); **Perspective** türü; tek yazar. **Problem:** Kodlama ajanları (kod yazıp çalıştıran LLM sistemleri) sosyal bilime, standartların yetişebildiğinden hızlı giriyor — 'vibe researching' (ajanı doğal dille yönlendirmek). Kanıt: 2026 başında **1.260 nicel sosyal bilimci** anketi (temsili değil): **%81** üretken yapay zekâyı araştırmasında kullanmış, **%20** haftada birden fazla kez kodlama ajanı kullanıyor (Lyttelton vd. 2026); bir geliştiricinin **~207.000 araştırma oturumunun %48'i veri analizi** (Hermle vd. 2026). **Tez:** 'Yapmayı devret, yargı vermeyi bırakma.' Ajanın çıktısı akıcı ve bütün görünür; 'yeniden hesaplanınca temiz çıkan' hatalar pahalı değildir → **sadece çıktıyı kontrol etmek yetmez**. Dört gereklilik: **(1) Specification** (plan/kimlik: araştırmacı soruyu, estimandı, iddiayı ve ön-kaydı belirler; plan ajanın düzenleyemeyeceği bir dosyada), **(2) Containment** (ajanın okuyabileceği/çalıştırabileceği/gönderebileceği şeylerle sınırlamak; veri raylarına göre dereceli), **(3) Recording** (kaydı **ajan değil, harness** tutar; ajanın düzenleyemeyeceği log), **(4) Verification** (bir iddiaya giren her çıktı, araştırmacının seçtiği ve savunabildiği **bağımsız, engelleyici** bir kontrolden geçer). **İpuçları (her ajan için geçerli 5 pratik):** ilk istemden önce ajanın neyi okuyabileceğine karar ver; plan dosyasını ajanın düzenleyemeyeceği biçimde yaz; kodu incelemeye açık betik dosyalarında tut ve sonuçları yazmadan önce dondur; kontrolleri **işi durduran** ('blocking') hale getir; †son iddiaları proje dışından bir okuyucuya ver (harness bunu sağlamıyor). **Kendi harness'ı** (Figure 3): Set up → Plan → Analyse → Lock → Package aşamaları, her aşama bir **script denetimli gate** ile bitiyor; 'Reviewer agents' taslağı 'simulated review'den geçiriyor; **sınırları:** hook 'kooperatif bir koruma' (gerçek bir sandbox değil); imza okumadan da verilebilir; **dış okuyucu yok**; **containment doğrulanmadı** (log taraması yapılmamış). **Toplumsal/örgütsel öneriler:** dergiler **ajan-katkı beyanı** (10 alanlı Box 3) ve araç-yazılı **log'u provenance kaydı** olarak istesin; kurum protokolleri hangi araçların nerede çalıştığını ve hangi veriyi görebileceğini adlandırsın; **onam formları AI araçlarından söz etmiyorsa 'izin yok' sayılmalı**; ajan ölçeğinde toplanan kamuya açık insan verisi etik inceleme gerektirir. **Kanıt/ölçüm uyarıları (yazarın):** ajan kullanıcıları 6 ayda **%75 daha fazla çalışma/working paper** bildirmiş (betimsel fark, dergi gönderiminde artış yok); bir yönetim dergisinde 2022 sonrası gönderiler **%42** artmış, yazım kalitesi düşmüş (Gartenberg vd. 2026); 50 sık atıflı LLM bulgusunun 20 yeni modelde yeniden koşulmasında **%44'ü geçersizleşmiş**, medyan **14,7 ay** (Queen & Zou 2026). 'Verification debt' (Gopalan & Narayanan 2026). **Sınırlar (yazarın kendisi):** makale bir **'conjecture'** — test edilmemiş; öneriler test edilmemiş; tek yazar, tek harness, Perspective (yeni veri yok); anket temsili değil; 'insan okuyucu, üretici aileye ait bir modelden daha çok yorum hatası yakalar mı?' sorusu **açık** (öngörü: yakalamazsa tez çürür). **Türkiye/ilgi:** Türkiye verisi yok; bizim OKF hattımız için doğrudan uygulanabilir çerçeve (özellikle 'kaydı ajan değil harness tutar' ve 'çıktıyı bağımsız blocklayıcı kontrol' ilkeleri). 

## Key Points

- Yongjun Zhang, Responsible vibe researching: how social scientists should use coding agents — SocArXiv ön baskı, 11 Ara 2026, 31 s., DOI 10.31235/osf.io/duw9h_v1, tek yazar.
- Tez: delegating the doing, keeping the judgement; dört gereklilik: specification, containment, recording, verification.
- Kanıt: 1.260 nicel sosyal bilimci (temsili değil) — %81 üretken AI kullandı, %20 haftalık kodlama ajanı; ~207.000 oturumun %48'i veri analizi.
- Sadece çıktıyı kontrol etmek yetmez: akıcı/temiz görünen çıktı yeniden hesaplanmış sonuçla uyumlu görünür; hatalar 'recompute'la temiz çıkar.
- 5 pratik: okuma sınırı, düzenlenemez plan dosyası, script+review+dondurma, bloklayan kontroller, proje dışı okuyucu.
- Harness (Fig 3): Set up → Plan → Analyse → Lock → Package, script denetimli gate'ler + Reviewer agents; sınırları: hook kooperatif, imza görmeden verilebilir, dış okuyucu yok, containment doğrulanmadı.
- Öneriler: ajan-katkı beyanı (10 alanlı Box 3), araç-yazılı log provenance, kurumsal protokoller, onam formları AI demiyorsa izin yok, kamu verisi etik inceleme.
- Uyarılar: ajan kullanıcıları %75 daha çok working paper (betimsel); bir yönetim dergisinde gönderim %42 arttı, kalite düştü; 50 LLM bulgusunun %44'ü 14,7 ayda geçersizleşti.
- Sınırlar: conjecture (test edilmemiş), tek yazar, yeni veri yok, anket temsili değil.
- Kanıt zinciri: X (@aaiashn) → OSF API (duw9h_v1) → arXiv-preview.pdf (31 s.) pdftotext ile tam metin okundu.

## Turkey Context

**Türkiye verisi yok** — çerçeve ülkeden bağımsız. Yine de Türkiye sosyal bilimi için dersler: (1) **onam/veri kullanım sözleşmeleri** AI araçlarından söz etmiyorsa 'izin yok' → Türkiye'deki üniversite etik kurullarında bu boşluk aynen var; (2) **kaydı ajan değil harness tutar** ve kodu incelemeye açık tutma ilkeleri, dergi gönderimlerinde 'ajan sözleşmesi/log' farkındalığı gelişmemiş alanlarda ilk kez standart öneriyor.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
- [[concepts/sorumlu-vibe-arastirma.md|Sorumlu Vibe Araştırma (Responsible Vibe Researching)]]
- [[concepts/nitel-arastirmada-llm.md|Nitel Araştırmada LLM]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/osf-io.md|Osf Io]]
- [[entities/yongjun-zhang.md|Yongjun Zhang]]

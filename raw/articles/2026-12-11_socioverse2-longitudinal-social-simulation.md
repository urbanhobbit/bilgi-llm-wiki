---
type: raw_article
title: 'SocioVerse2: A Longitudinal Dynamic Social Simulation Framework (Fudan University, sii-research)'
description: '**Soru:** Bir politika önerisini gerçek topluma uygulamadan önce simüle edilmiş bir toplumda test edebilir miyiz? SocioVerse2, Fudan Üniversitesi''nin açık kaynak projesi; sabit bir LLM-ajan popülasyonunu zaman içinde değişen bir ortamda yaşatıp, bir müdahaleyi dallandırarak "politika varken" ile "yokken" dünyalarını ajan-ajan karşılaştırıyor. Panel verisi DuckDB''de SQL ile sorgulanıyor. Siyaset bilimi için metodolojik olarak heyecan verici ama "sentetik toplum" geçerliliği tartışmalı.'
resource: https://github.com/sii-research/SocioVerse2
tags:
- kurator
- ai-toplum
- metodoloji
- yuksek
- simulasyon
- llm-ajan
timestamp: '2026-12-11T17:45:00Z'
source_file: 2026-12-11_user-links-adhoc.json
category: AKADEMİK ÖZEL
priority: orta
roles:
- tool
- method
published: '2026-09-25'
confidence: medium
---

# SocioVerse2 (Fudan University, sii-research)

**Author(s) / Kurum:** Shanghai Innovation Institute (sii-research) — Fudan University ekosistemi

**Yayım:** arXiv teknik raporu 2026-09-21 ([arXiv:2609.24911](https://arxiv.org/abs/2609.24911)); v0.2.0 açık kaynak 2026-09-25

**Source:** [https://github.com/sii-research/SocioVerse2](https://github.com/sii-research/SocioVerse2) — Proje sayfası: [socioverse.fudan-disc.com](https://socioverse.fudan-disc.com/)

**Lisans / dil / durum:** Apache-2.0, Python 3.11+, PyPI'da `socioverse2`. GitHub: ~29 yıldız, 4 fork (Aralık 2026 itibarıyla). Öncülü SocioVerse (2025-04, arXiv:2504.10157) 10 milyon gerçek kullanıcı havuzu üzerinde bir "dünya modeli" tanıtmıştı.

**Etiket (X'te paylaşan):** Marco Le Moglie, 10 Aralık 2026 — "Could you try out a policy on a simulated society first?"

## Summary

**Ne yapıyor:** SocioVerse2, **boylamsal** bir sosyal simülasyon çerçevesi. Kalıcı kimliklere sahip sabit bir LLM-ajan popülasyonu, değişen bir ortamda adım adım "yaşıyor"; her adım her ajan için bir **panel satırı** kaydediyor. Çerçeve iki döngü üzerine kurulu:

1. **Boylamsal simülasyon döngüsü.** Hedef popülasyon, gerçek dünya sinyalleriyle beslenen evrilen bir ortamda adım adım simüle ediliyor. Seçilen bir adımda bir **müdahale** (zamanlanmış olay ya da bilgi yayını) tetikleniyor; bir **branch (dal)** ebeveynin önceki adımlarını *birebir yeniden oynatıyor* (LLM çağrısı olmadan) — böylece tedavi ve kontrol grubu ajan-ajan karşılaştırılabilir kalıyor.
2. **Kontrol edilebilir araştırma döngüsü.** Çalışmanın kendisi (popülasyon, ortam, davranış modeli, çalıştırma ayarları) düzenlenebilir bir durum; her düzenleme yeni bir **versiyon** ya da **dal** olarak saklanıyor — böylece tasarımlar üzerine yazılmak yerine karşılaştırılıyor.

**Altyapı:** Araştırmacı kontrol noktalarıyla birleştirilebilir iş akışı becerileri (`/sv-*`); isteğe bağlı barındırılan veri servisleri (persona havuzları, "point-in-time" garantili olay/sinyal kaynakları); denetlenebilirlik için **grounding ledger**, versiyon manifestosu ve olaylar tablosu. Sonuç **panel verisi**; her ajanın yörüngesi ve her toplam metrik **DuckDB** üzerinde düz SQL ile sorgulanabiliyor.

**Anahtar kavramlar:** Population (kalıcı id'li persona havuzu) · Environment (her ajanın her adımda gözlediği şey; fiziksel/bilgi × makro/yerel eksenleri) · Behavior model (kural, LLM ya da karışım) · Intervention (zamanlanmış olay ya da yayın; gözlemden önce tetiklenir) · Branch (t* adımından sonra yalnızca müdahale ekleyen versiyon; öncesi ebeveynden LLM'siz oynatılır → tedavi/kontrol çifti) · Version (0. adımdan çalışan diğer düzenleme) · Fork (yeni id altında referans çalışmanın kopyası).

**Kullanım:** `pip install socioverse2` ya da depodan `pip install -e ".[dev,viz]"`. API anahtarı olmadan `python scripts/demo_offline.py` ile deterministik (`llm_kind: scripted`) bir örnek çalıştırılabiliyor; çıktı DuckDB'de panel + metrics + events tabloları olarak duruyor.

**Ek:** SocioVerse Challenge 2026 (AI4SS — Human–AI Collaboration and Social Governance), üç izlek, 17.600 $ ödül havuzu; sonuçlar LASS 2026 @ CIKM 2026 ile paylaşılıyor. 11 ABM kıyaslama çalışması ve Chicago çalışması eşlik eden [SocioVerse-ABM](https://github.com/Lishi905/SocioVerse-ABM) deposunda.

## Neden Önemli

- **Politika öncesi test (policy pre-testing):** "Bu politika varken" ile "yokken" dünyalarını aynı ajan popülasyonu üzerinde karşılaştırma fikri, deneysel siyaset biliminin kontrol mantığını sentetik bir topluma taşıyor. Refah devleti, sosyal politika, bilgi yayını etkisi gibi sorular için düşük maliyetli bir "counterfactual sandbox".
- **Boylamsal + panel yapısı:** Çoğu LLM-simülasyon tek anlık fotoğraf üretirken, bu çerçeve zaman içi yörünge ve ajan-içi değişimi kaydediyor — bu, siyaset biliminin ihtiyaç duyduğu türden panel verisi.
- **Denetlenebilirlik vurgusu:** Grounding ledger ve versiyon manifestosu, "sentetik sonuç nereden geldi" sorusunu izlenebilir kılmayı hedefliyor.

## Ciddi Sınırlılıklar (eleştirel not)

- **"Sentetik toplum" geçerliliği.** LLM ajanları gerçek seçmen değil; persona havuzu ne kadar iyi kurulursa kurulsun, ajanların politika tepkileri eğitim verisindeki örüntüleri ve model yanlılıklarını yansıtır. Bir "counterfactual" ancak ajanların davranış modeli gerçekçiyse anlamlıdır — ki bu doğrulanması zor bir varsayım.
- **Doğrulama eksikliği.** Gerçek bir politika müdahalesiyle (ör. saha deneyi, doğal deney) karşılaştırılmadan simülasyon çıktısının politika kanıtı sayılması riskli. Bu çerçeve **hipotez üretme** ve **mekanizma keşfi** için güçlü; **kanıt** için değil.
- **Şeffaflık:** Persona havuzunun nasıl oluşturulduğu, ajan davranış modellerinin kalibrasyonu ve "grounding"in gerçek dünyayı ne ölçüde temsil ettiği, sonuçların genellenebilirliğini belirler; bunlar kullanıcı tarafında dikkatle denetlenmeli.

## Türkiye Bağlamı

Türkiye'de politika yapımında ön-test kültürü zayıf; bir politika genellikle pilot ya da saha deneyi olmadan ulusal ölçekte uygulanıyor. SocioVerse2 tarzı bir çerçeve — eğer dikkatli kalibre edilirse — iki alanda ilginç olabilir:

1. **Bilgi/dezenformasyon müdahaleleri:** "Bu medya okuryazarlığı kampanyası yayına girerse 6 ay sonra enformasyon ortamı nasıl değişir?" sorusunu simüle etmek, seçim öncesi bilgi operasyonlarına karşı planlamada bir ön-test aracı olabilir.
2. **Sosyal politika:** Asgari ücret, sosyal yardım ya da eğitim reformlarının dağıtımsal ve tutumsal etkilerini simüle etmek.

**Uyarı:** Türkiye'nin yüksek kutuplaşması, güçlü lider kimliği ve etnik/dini eksenlerin iç içe geçmesi, ajan davranış modelinin kalibrasyonunu özellikle zorlaştırır. Bu çerçeve Türkiye'de ancak gerçek saha deneyleriyle **birlikte** ve doğrulama amacıyla kullanılmalı; tek başına politika kanıtı olarak sunulmamalı.

## Bağlantılı

- [[concepts/sentetik-toplum-ve-llm-simulasyonu.md|Sentetik Toplum ve LLM Simülasyonu]]
- [[concepts/yapay-zeka-demokrasi.md|Yapay Zeka ve Demokrasi]]
- [[concepts/muzakereci-demokrasi.md|Müzakereci Demokrasi]]
- [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma]]

## 🔗 İlgili Bağlantılar
### 🏛 İlgili Kurum/Kişiler
- [Fudan University / sii-research (GitHub)](https://github.com/sii-research/SocioVerse2)
- [[entities/arxiv-org.md|arXiv]]

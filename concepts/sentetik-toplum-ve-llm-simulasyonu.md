---
type: concept
title: 'Sentetik Toplum ve LLM Simülasyonu (Synthetic Society / LLM-Agent Simulation)'
description: 'LLM ajanlarından oluşan yapay popülasyonlarla sosyal dinamikleri, politika etkilerini ve bilgi yayılımını simüle etme yaklaşımı. Politika ön-testi, counterfactual dallandırma ve boylamsal panel üretimi vaat eder; ama "sentetik toplum" geçerliliği ve gerçek veriyle doğrulama eksikliği ciddi sınırlılıklardır.'
tags:
- kavram
- yapay-zeka
- metodoloji
- simulasyon
- demokrasi
- kutuplasma
timestamp: '2026-12-11T17:50:00Z'
created: 2026-12-11
updated: 2026-12-11
sources:
- raw/articles/2026-12-11_socioverse2-longitudinal-social-simulation.md
related:
- yapay-zeka-demokrasi
- muzakereci-demokrasi
- duygusal-kutuplasma
confidence: low
---

# Sentetik Toplum ve LLM Simülasyonu

## Tanım

Sentetik toplum, gerçek bireylerden değil **LLM ajanlarından** oluşan bir yapay popülasyon üzerinde sosyal dinamikleri simüle etme yaklaşımıdır. Her ajanın bir personası (demografi, tutum, kimlik) vardır; bir ortamda etkileşir ve zaman içinde davranış üretir. Siyaset biliminde üç amaca hizmet ediyor:

1. **Politika ön-testi:** Bir müdahaleyi gerçek topluma uygulamadan önce "varken/yokken" dünyalarını karşılaştırmak.
2. **Mekanizma keşfi:** Hangi koşulda hangi tutumun değiştiğini kontrollü biçimde izlemek.
3. **Ölçek genişletme:** Anket ve deneylerin pahalı olduğu soruları (ulusal ölçek, uzun zaman ufku) ucuz simülasyonla keşfetmek.

## Somut örnek: SocioVerse2

[[raw/articles/2026-12-11_socioverse2-longitudinal-social-simulation.md|SocioVerse2]] (Fudan University, sii-research, 2026), bu yaklaşımın şu an en gelişkin açık kaynak örneği: kalıcı id'li sabit ajan popülasyonu, adım adım evrilen ortam, **branch (dal)** mekanizmasıyla ebeveyn çalışmanın önceki adımlarını LLM'siz yeniden oynatıp tedavi/kontrol karşılaştırması sağlıyor, çıktı DuckDB'de SQL ile sorgulanabilen panel verisi.

## Neden Çekici

- **Kontrollü counterfactual:** Gerçek toplumda imkânsız olan "aynı ajanlar, farklı dünya" karşılaştırması.
- **Maliyet:** Saha deneyine göre çok ucuz, hızlı.
- **Boylamsal yapı:** Tek anlık fotoğraf yerine zaman içi yörünge.

## Ciddi Sınırlılıklar

- **Geçerlilik:** Ajanlar gerçek seçmen değil; davranışları modelin eğitim verisindeki örüntüleri ve yanlılıkları yansıtır. "Sentetik toplum" ancak ajan davranış modeli gerçekçiyse anlamlı.
- **Doğrulama:** Gerçek saha deneyi ya da doğal deneyle karşılaştırılmadan bir simülasyon çıktısını politika kanıtı saymak riskli. Bu tür çerçeveler **hipotez üretme** için güçlü, **kanıt** için zayıf.
- **Temsil:** Persona havuzunun nasıl oluşturulduğu, kimin temsil edilip kimin edilmediği, sonuçların genellenebilirliğini belirler. Türkiye gibi etnik/dini/siyasal eksenlerin iç içe geçtiği toplumlarda kalibrasyon özellikle zor.
- **Etik:** Sentetik sonuçların "gerçek kamuoyu" gibi sunulması, politika yapıcıları yanlış yönlendirebilir.

## Türkiye'de Kullanım Potansiyeli

Türkiye'de politika ön-test kültürü zayıf. Sentetik toplum çerçeveleri en çok (a) bilgi/dezenformasyon müdahalelerinin ön-testi ve (b) sosyal politika (asgari ücret, yardım, eğitim) etkilerinin keşfinde ilginç olabilir. Ancak yüksek kutuplaşma ve etnik/dini eksenin iç içe geçmesi, ajan davranış modelini kalibre etmeyi özellikle zorlaştırır — bu nedenle Türkiye'de ancak gerçek saha deneyleriyle **birlikte** ve doğrulama amacıyla kullanılmalı.

## Bağlantılı

- [[concepts/yapay-zeka-demokrasi.md|Yapay Zeka ve Demokrasi]]
- [[concepts/muzakereci-demokrasi.md|Müzakereci Demokrasi]]
- [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma]]
- [[raw/articles/2026-12-11_socioverse2-longitudinal-social-simulation.md|SocioVerse2 (Fudan, 2026)]]

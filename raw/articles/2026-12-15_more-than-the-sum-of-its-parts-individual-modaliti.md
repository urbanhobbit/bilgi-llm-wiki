---
type: raw_article
title: More Than the Sum of Its Parts? Individual modalities and their impact on classifying
  Political Short Videos with multimodal LLMs
description: '**Yannick Winkler, Hannah Fecher, Pablo Jost** (Department of Communication,
  Johannes Gutenberg University Mainz) — **"More Than the Sum of Its Parts? Individual
  modalities and their impact on classif...'
resource: https://osf.io/preprints/socarxiv/pf4ae_v2
tags:
- akademik
- medium
timestamp: '2026-12-20T14:59:37Z'
source_file: 2026-12-20_user-links-adhoc-8.json
category: AKADEMİK ÖZEL
priority: medium
roles:
- method
published: '2026-12-15'
---

# More Than the Sum of Its Parts? Individual modalities and their impact on classifying Political Short Videos with multimodal LLMs

**Author(s):** Yannick Winkler; Hannah Fecher; Pablo Jost

**Published:** 2026-12-15

**Source:** [https://osf.io/preprints/socarxiv/pf4ae_v2](https://osf.io/preprints/socarxiv/pf4ae_v2)

## Summary

**Yannick Winkler, Hannah Fecher, Pablo Jost** (Department of Communication, Johannes Gutenberg University Mainz) — **"More Than the Sum of Its Parts? Individual modalities and their impact on classifying Political Short Videos with multimodal LLMs"**, **SocArXiv ön baskı v2, 15 Ara 2026**, 38 s., DOI `10.31235/osf.io/pf4ae_v2`, **hakem değerlendirmesi yok** ('Preprint, not peer reviewed'). **Soru:** Çok kipli (multimodal) LLM'ler politik kısa videoları sınıflandırırken hangi modaliteye ihtiyaç duyuyor? Video anlamı **görüntü, ses, konuşma ve ekran yazısı** arasında dağıtır — bunlar **gereksiz (fazlalık)** mi yoksa her biri diğerinin eksik kalanını mı taşıyor? **Veri/tasarım:** **2.853 politik kısa video**, Alman parti ve aday hesaplarından **TikTok ve Instagram** (1 Haz 2024 – 23 Şub 2025); **test kümesi 572 video**; her video **Gemini 2.5 Pro** ile **4 girdi modalitesinde** sınıflandırıldı: tam video, **sessiz video**, ses, otomatik transkript (Whisper) — **her modalitede video başlığı (caption) da var**; altın standart: tam görsel-işitsel materyalden insan kodlaması; **gizli güvenilirlik testi 165 video** (Brennan-Prediger kappa ≥ .67 çoğu kategoride; **acclaim .61**, ekran yazısı .65); her coder için **dört modaliteye karşılık gelen** kappa hesabı. **Bulgular:** (1) **Transkript (+caption) tam video kadar iyi**: negatif kampanya F1 **.79 [.71,.85]** vs tam video **.80 [.73,.86]**; **acclaim** .69 vs .70; dolaylı çağrıların çoğunda fark yok. (2) **Doğrudan hitap** (direct address) ve **oy çağrısı** (call to vote) transkriptte küçük ve **anlamlı olmayan** dezavantaj — iki aynı-girdi koşulu arasındaki fark kadar. (3) **Ses, transkripte hiçbir şey katmıyor** ('audio added nothing over it'). (4) **Modelin kodlaması modaliteler arasında, aynı girdinin tekrar koşularından daha çok değişiyor** — yani bu denklik **modaliteler arası fazlalık** olarak yorumlanıyor (model girdiyi yok sayıyor değil). (5) **Caption'ı çıkarmak** performansı düşürüyor (direct address'te F1 −.18, full video ve transkript için) → başlık taşıyıcı bilgi. **Maliyet:** Pro ile **transkript $0.029/video**, **tam video $0.043/video** → transkript **%33 daha ucuz**, F1 ortalamada **.01 daha düşük** (≥5 pozitif vaka olan 7 kategoride). Gemini 2.5 **Flash**: transkript **$0.009**, tam video $0.015 (Pro'nun %32–34'ü); F1 Pro'ya göre ort. **.01** (transkript) / **.06** (tam video) düşük. **Kategoriler (test kümesi):** acclaim %39,0; negatif kampanya %29,1; doğrudan hitap %68,3; oy çağrısı %19,8; partiye katılma %1,7; bağış %0,4; çevrimdışı eylem çağrısı %11,7; çevrimiçi eylem çağrısı %10,8; ekran yazısı %54,5; altyazı %62,8; selfie %8,4; üçüncü kişi kaydı %93,6 vb. **Sınırlar (yazarın kendi):** tek model ailesi (**Gemini 2.5**), tek dil (Almanca), tek siyasi bağlam (Almanya); en fazla **30 saniyelik** klipler; negatif kampanya prompt'u test videolarıyla geliştirildi → o kategorinin mutlak performansı iyimser olabilir; insan kontrolü yalnız **48 video**; caption'sız koşunun altın standardı caption görmüş kodlayıcılardan → caption'ın taşıdığı bilgiyle ölçülmüş, saf görsel-işitsel kodlamayı göstermiyor; 'insanlar iki modalitede birbirine benzeyen kodlama yaptı' (önce sessiz video izlenmiş). **Kanıt:** OSF API → preprint_modalities_v2.pdf (409.206 B, 38 s.) indirildi, pdftotext ile tam metin okundu (118.506 kr). 

## Key Points

- Winkler, Fecher & Jost (JGU Mainz) — SocArXiv ön baskı v2, 15 Ara 2026, 38 s., DOI 10.31235/osf.io/pf4ae_v2, hakem değerlendirmesi yok.
- Veri: 2.853 Alman parti/aday TikTok + Instagram kısa videosu (Haz 2024–Şub 2025); test 572; gizli güvenilirlik 165; Gemini 2.5 Pro, 4 modalite + caption.
- Bulgular: transkript ≈ tam video (negatif kampanya F1 .79 vs .80; acclaim .69 vs .70); doğrudan hitap ve oy çağrısında küçük, anlamsız dezavantaj; ses hiçbir şey katmıyor.
- Modelin kodlaması modaliteler arasında, aynı girdinin tekrar koşularından daha çok değişiyor → modalite fazlalığı; caption'ı çıkarınca direct address F1 −.18.
- Maliyet: transkript $0.029 vs tam video $0.043 (%33 ucuz, F1 ort. .01 düşük); Flash $0.009 / $0.015; Flash F1 Pro'nun .01/.06 altında.
- Güvenilirlik: Brennan-Prediger kappa ≥ .67 (acclaim .61, ekran yazısı .65); insan kontrolü 48 video.
- Sınırlar: tek model ailesi, tek dil, tek ülke, ≤30 saniye, prompt'un test sızıntısı, caption'sız koşu altın standardı caption görmüş.
- Türkiye yok — yalnız yöntem/maliyet transferi.
- Erişim: OSF API → PDF (38 s.) tam metin okundu.

## Turkey Context

**Türkiye yok** (Almanya, Almanca). **Yöntem dersi Türkiye'deki kısa video araştırmasına doğrudan**: (a) **transkript + caption**, tam videoyu pahalıya izlemekten neredeyse eşdeğer performansla çalışır (negatif kampanya, acclaim, çağrılar) — Türkiye'de TikTok/Instagram siyasi kısa videolarını binlerce ölçekte sınıflandırmak isteyen bir tasarım için **maliyet stratejisi**; (b) **ses modalitesi transkripte eklemede başarısız** — 'ses tonu/duygu' işin içine girince (ör. kızma, düşmanca üslup) bu çalışmanın kapsamı dışı, dikkat. ⚠️ **Kanıt yok** — bir ön baskı, Türkiye'ye dair hiçbir veri içermiyor; yalnız yöntem transfer edilebilir.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/kisa-video-haber-dogrulama.md|Kısa Video Haber Doğrulama (Short-Video News Verification)]]
- [[concepts/kisa-video-siniflandirmada-modalite-fazlaligi.md|Kısa Video Sınıflandırmada Modalite Fazlalığı]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/osf-io.md|Osf Io]]
- [[entities/yannick-winkler.md|Yannick Winkler]]

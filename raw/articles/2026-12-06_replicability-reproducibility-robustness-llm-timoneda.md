---
type: raw_article
title: 'Replicability, Reproducibility, and Robustness in Political and Social Science Research with Large Language Models (Timoneda & Vallejo Vera)'
description: '**Soru:** LLM çıktısı olasılıksal ve model/sürüm değiştikçe değişiyorsa, LLM ile üretilen ölçümlerin altındaki regresyon sonuçları nasıl doğrulanır? Timoneda ve Vallejo Vera, birebir çıktı eşitliği yerine **sonuçların dağılımına dayanan olasılıksal bir standart** öneriyor; üç veri setinde ölçüm tercihinin regresyon katsayısının **işaretini** dahi değiştirebildiğini gösteriyor.'
resource: https://arxiv.org/abs/2611.06639
tags:
- kurator
- akademik
- high
- metodoloji
- yapay-zeka
- acik-bilim
- arastirma-seffafligi
- olcum
timestamp: '2026-12-06T16:40:00Z'
category: AKADEMİK ÖZEL
priority: high
roles:
- method
- result
published: '2026-11-04'
confidence: high
---

# Replicability, Reproducibility, and Robustness in Political and Social Science Research with LLMs

**Author(s):** Joan C. Timoneda, Sebastián Vallejo Vera

**Published:** arXiv 2026-11-04 (v1), güncellenmiş 2026-12-06. arXiv:2611.06639 [cs.CL; cs.CY]

**Source:** [https://arxiv.org/abs/2611.06639](https://arxiv.org/abs/2611.06639)

**Kitap bağlamı:** *LLMs in Political and Social Science: Principles and Applications of Transformer Models*, Oxford University Press, **2027'de çıkacak** — bu metin **5. bölüm**. Veri ve kod: `github.com/llms-political-social-science-book-oup/book-code-data` (açık, son push 2026-10-28).

## Summary

**Soru:** LLM ile ölçüm yapan bir sosyal bilimcinin çıktısı **olasılıksaldır** — aynı prompt farklı koşuda, farklı modelde, farklı sürümde farklı sonuç verir. Bu değişkenlik aşağı akıştaki **istatistiksel sonuçları** etkiliyorsa, "replikasyon" ne demek olur?

**Kavramsal katkı:** Bölüm, üç terimi **ayırıyor** ve LLM bağlamında yeniden tanımlıyor — replikability, reproducibility, robustness. Ardından standart kaydırıyor: **birebir çıktı eşitliği yerine sonuçların dağılımına dayanan olasılıksal bir standart** öneriyor. Bu, NASEM'in (2019) "aynı veri + aynı kod = reprodüsibilite" tanımına LLM çağında yapılmış zorunlu bir düzeltme: model sürümü ve örnekleme sıcaklığı da "kod"un parçasıdır, ama sabitlenmesi çıktıyı sabitlemez.

**Metodolojik araçlar:**
- **Standardize prompt script** — prompt'un kendisini yeniden üretilebilir bir artefakt olarak sabitlemek.
- **Model-içi varyasyon testi** — encoder'lar (BERT tipi) ve decoder'lar (GPT tipi) için ayrı ayrı. Encoder ve decoder'ın hata yapısı farklı olduğu için ayrı ele alınıyor.
- **Hata-yapısı analizi (error-structure analysis)** — modellerin *nerede* hata yaptığını ve hatalarının **örtüşüp örtüşmediğini** teşhis ediyor. Örtüşen hata, sistematik yanlılık demek.

**En çarpıcı bulgu:** Üç veri setiyle gösteriliyor ki **ölçüm tercihi (hangi model/prompt) aşağı akış regresyon katsayılarının işaretini tersine çevirebiliyor.** Yani LLM tabanlı ölçüm sadece "gürültü" eklemiyor — **bulgunun yönünü** değiştirebiliyor.

**Çözüm ve bedeli:** Mevcut **tasarım temelli düzeltmeler** (gold-labeled alt-örneklem ile doğrulama) geçerliliği geri getiriyor, ama **tahmin hassasiyeti (precision) pahasına**. Bölümün **asıl katkısı**: düzeltme adımında hassasiyeti artıran, geçerliliği korurken **açık ağırlıklı (open-weight) modellerin yığılmış topluluğu (stacked ensemble)**.

## Anahtar Bulgular

1. LLM çıktı varyansı, **aşağı akış istatistiksel çıkarımı** bozacak kadar büyük.
2. Ölçüm tercihi **regresyon katsayısının işaretini çevirebilir** — bu bir "gürültü" değil, yanlış yöne çıkarım riski.
3. Birebir çıktı eşitliği yanlış standart; doğrusu **dağılımsal/olasılıksal** standart.
4. Encoder ve decoder modelleri **farklı hata yapıları** üretiyor → ayrı test edilmeli.
5. Gold-label düzeltmesi geçerliliği kurtarır ama hassasiyeti düşürür; **stacked ensemble** bu dengeyi iyileştiriyor.
6. Hataların **örtüşmesi** teşhis edilebilir bir sinyal — örtüşen hata sistematik yanlılığa işaret eder.

## Yöntem Notu

- **Üç veri seti** üzerinde test; LLM ile metin sınıflandırma/ölçüm → downstream regresyon.
- **Encoder vs. decoder** ayrımı: model-içi varyasyon her iki ailede ayrı ölçülüyor.
- **Gold-labeled subsample** ile design-based correction — klasik ölçüm hatası düzeltme mantığının LLM uyarlaması.
- **Stacked ensemble**: açık ağırlıklı modellerin birleştirilmesiyle hassasiyet kaybını azaltma.
- Kod ve veri **açık** (GitHub). Bu, makalenin kendi argümanıyla tutarlı bir şeffaflık pratiği — [[concepts/arastirma-seffafligi-ve-acik-bilim.md|Araştırma Şeffaflığı ve Açık Bilim]].

## Sınırlılıklar

- **Kitap bölümü** — hakemli dergi makalesi değil; arXiv v1→v2 arasında (4 Kasım → 6 Aralık) içerik değişmiş olabilir, sürüm belirtilmeli.
- **Üç veri seti** sınırlı; alan (metin sınıflandırma) görece dar — açık uçlu kodlama, özetleme veya üretken görevler kapsam dışı.
- **Stacked ensemble'ın maliyeti** (hesaplama, API/kendi donanımı) tartışılmıyor; küçük bütçeli araştırmacılar için pratik değil olabilir.
- **Encoder/decoder ayrımı hızla eskiyor** — piyasada hibrit ve reasoning modelleri yaygınlaşıyor; ikili ayrım 2027 kitap yayınında güncelliğini yitirebilir.
- **Olasılıksal standart** operasyonel olarak nasıl raporlanacak (dağılımın hangi özeti? kaç koşu?) bölümde tam sabitlenmemiş.

## Türkiye Bağlamı

KURATOR'ün kendi pipeline'ı bu sorunun içinde: LLM ile link sınıflandırma (`link-classifier`), kavram çıkarımı ve ölçüm artefaktı tartışmaları yapılıyor. Bu bölümün doğrudan dersi: **model adı + sürümü + prompt loglanmadan** üretilen hiçbir sınıflandırma sonucu "reprodüse edilebilir" sayılmamalı. Wiki'deki `concepts/kuram-operasyonellestirme-llm.md` sayfasının gösterdiği **kuramsal kayma** riski ile bu bölümün gösterdiği **işaret değişimi** riski aynı ailenin iki üyesi: ikisi de LLM'in kuramla veri arasına sessizce giren bir tercüman olduğunu söylüyor.

Ayrıca Türkiye'deki anket araştırması pratiği için: metin verisi (açık uçlu sorular, gazete içeriği, sosyal medya) giderek daha fazla LLM ile kodlandığı için, bu bölümdeki **gold-labeled subsample** disiplini yerel araştırmalarda standart hale getirilmeli.

## İlgili

- [[concepts/llm-caginda-replike-edilebilirlik.md|LLM Çağında Replike Edilebilirlik ve Olasılıksal Standart]] — bu makalenin kavram sayfası
- [[concepts/reprodusibilite-ve-replike-edilebilirlik.md|Reprodüsibilite ve Replike Edilebilirlik]] — NASEM'in klasik ayrımı; bu bölüm onu LLM'e uyarlıyor
- [[concepts/olcum-araclari.md|Ölçüm Araçları]] — bulguların ölçüm aracına bağımlılığı (Bankert & Zingher 2026); aynı hattın LLM versiyonu
- [[concepts/kuram-operasyonellestirme-llm.md|LLM ile Kuram Operasyonelleştirme ve Kuramsal Kayma]] — kardeş risk: kuramın sessizce dönüşmesi
- [[concepts/arastirma-seffafligi-ve-acik-bilim.md|Araştırma Şeffaflığı ve Açık Bilim]]
- [[concepts/yapay-zeka-ile-bilimsel-modelleme.md|Yapay Zekâ ile Bilimsel Modelleme]]
- [[raw/articles/2026-10-14_timoneda-synthetic-imputation-sparse-categories.md|Timoneda — Synthetic Imputation for Sparse Categories]] — aynı yazarın wiki'deki diğer çalışması

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
- [[concepts/platform-seffaflik.md|platform-seffaflik]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/arxiv-org.md|Arxiv Org]]
- [[entities/arxiv-org.md|arXiv]]
- [[entities/joan-c-timoneda.md|Joan C. Timoneda]]

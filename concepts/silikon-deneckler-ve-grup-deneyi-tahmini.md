---
type: concept
title: Silikon Denekler ve Grup Deneyi Tahmini
description: 'LLM simülasyonlarının ("silikon denekler") insan deneysel katılımcılarının yerine geçip geçemeyeceği: tedavi YÖNÜ kurtarılabilir, BÜYÜKLÜĞÜ değil; yanlı insan örneklemi gibi silikon örneklem de bilgilendirici olabilir. Kullanım biçimi ikame değil, insan deneyine değer muameleleri seçen triage.'
tags:
- kavram
- yapay-zeka
- metodoloji
- deneysel-tasarim
- olcum
timestamp: '2026-12-06T19:15:00Z'
created: 2026-12-06
updated: 2026-12-06
sources:
- raw/articles/2026-12-06_using-language-models-predict-group-experiment-results.md
related:
- arastirma-sonucu-tahminleme
- sentetik-populasyonlar
- sentetik-odak-gruplari
- llm-caginda-replike-edilebilirlik
- olcum-araclari
confidence: medium
---

# Silikon Denekler ve Grup Deneyi Tahmini

## Tanım

**Silikon deneck** (silicon subject), bir deney muamelesine insan yerine yanıt veren LLM simülasyonudur. Soru şudur: bu simülasyonlar insan katılımcıların yerini alabilir mi — ve alabiliyorsa **hangi bakımdan**?

Zhu vd. (2026), Kertzer vd. (2022) dış politika deneylerinde insan ve silikon yanıtlarını karşılaştırarak cevabı üç parçaya bölüyor.

## Üç Parçalı Cevap

**1. Tedavi yönü kurtarılabilir.** Üç deneyde de silikon denekler, muamelenin etkiyi artırdığını mı azalttığını mı doğru buluyor. Yani "bu muamele işe yarıyor mu" sorusunda işaret doğru çıkıyor.

**2. Etki büyüklüğü kurtarılamaz — ama bu ölümcül değil.** Silikon örneklem büyüklüğü yanlış tahmin ediyor. Kritik argüman: **yanlı insan örneklemleri de bilgilendiricidir.** Yanlılığın yönü biliniyorsa, ölçek hatası bilgi taşımayı engellemez. Bu, "LLM anketleri işe yarar mı" tartışmasındaki en yaygın kısa devreyi (büyüklük hatası = başarısızlık) düzeltir.

**3. Grup etkileşimi en zayıf yer.** Sadakat göreve ve **danışma yapısına** göre değişiyor. Grup deneylerinin asıl değeri etkileşim (müzakere, sosyal baskı, ortak bilgi oluşumu); birey simülasyonlarının toplamı bunu üretmez. "Group experiment" başlığı bu nedenle biraz iddialı.

## Doğru Kullanım: Triage, İkame Değil

Yazarların önerisi mütevazı: silikon denekler **insan grup deneyine girmeye değer muameleleri elemek** için kullanılmalı. Yani pahalı/yavaş insan deneyinin **ön filtresi**. Sonucu ikame etmek değil, hangi muamelelerin test edilmeye değer olduğuna karar vermek.

Bu konum, [[concepts/arastirma-sonucu-tahminleme.md|Araştırma Sonucu Tahminleme]] literatürüyle aynı mantık çizgisinde: tahmin, "ne biliyoruz" sorusunu puanlanabilir hale getirir.

## En Ciddi İtiraz: Veri Sızıntısı

Kertzer vd. (2022) **yayımlanmış** bir çalışma. Modelin eğitim korpusunda olma ihtimali yüksek. Eğer öyleyse silikon denek muameleyi **tahmin etmiyor**, yayımlanmış sonucu **hatırlıyor** olabilir. Bu, LLM tahmin literatürünün bilinen tuzağı (knowledge cut-off kontrolü) ve bu makalenin özetinde böyle bir kontrol raporlanmıyor. Yeni/orijinal bir deneyle tekrarlanmadan bu bulgu **nedensel olarak güvenilir sayılmamalı** — `confidence: medium` bu yüzden.

## Bağlantılı

- [[raw/articles/2026-12-06_using-language-models-predict-group-experiment-results.md|Using Language Models to Predict Group Experiment Results (Zhu vd. 2026)]]
- [[concepts/arastirma-sonucu-tahminleme.md|Araştırma Sonucu Tahminleme]]
- [[concepts/sentetik-populasyonlar.md|Sentetik Popülasyonlar ve Birey-Tabanlı Simülasyon]]
- [[concepts/sentetik-odak-gruplari.md|Sentetik Odak Grupları]]
- [[concepts/llm-caginda-replike-edilebilirlik.md|LLM Çağında Replike Edilebilirlik ve Olasılıksal Standart]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları]]

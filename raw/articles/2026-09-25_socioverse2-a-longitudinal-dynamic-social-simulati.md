---
type: raw_article
title: 'SocioVerse2: A Longitudinal Dynamic Social Simulation Framework (Fudan University,
  sii-research)'
description: SocioVerse2, Fudan Üniversitesi ekosistemindeki Shanghai Innovation Institute'nin
  (sii-research) açık kaynaklı, boylamsal sosyal simülasyon çerçevesi. Kalıcı kimliklere
  sahip sabit bir LLM-ajan popüla...
resource: https://github.com/sii-research/SocioVerse2
tags:
- akademik
- genel
- medium
timestamp: '2026-12-12T14:29:33Z'
source_file: 2026-12-11_categorized.json
category: AKADEMİK ÖZEL; GENEL
priority: medium
roles:
- method
published: '2026-09-25'
---

# SocioVerse2: A Longitudinal Dynamic Social Simulation Framework (Fudan University, sii-research)

**Author(s):** Shanghai Innovation Institute (sii-research), Fudan University ekosistemi

**Published:** 2026-09-25

**Source:** [https://github.com/sii-research/SocioVerse2](https://github.com/sii-research/SocioVerse2)

## Summary

SocioVerse2, Fudan Üniversitesi ekosistemindeki Shanghai Innovation Institute'nin (sii-research) açık kaynaklı, boylamsal sosyal simülasyon çerçevesi. Kalıcı kimliklere sahip sabit bir LLM-ajan popülasyonu, gerçek dünya sinyalleriyle beslenen evrilen bir ortamda adım adım 'yaşıyor' ve her adım her ajan için bir panel satırı olarak kaydediliyor. Çerçeve iki döngü üzerine kurulu: boylamsal simülasyon döngüsü ve kontrol edilebilir araştırma döngüsü. Seçilen bir adımda bir müdahale (zamanlanmış olay ya da bilgi yayını) tetikleniyor; oluşturulan dal, ebeveynin önceki adımlarını LLM çağrısı olmadan birebir yeniden oynatıyor, böylece tedavi ve kontrol grubu ajan-ajan karşılaştırılabiliyor. Çalışmanın kendisi (popülasyon, ortam, davranış modeli, çalıştırma ayarları) düzenlenebilir bir durum olarak tutuluyor ve her düzenleme yeni bir versiyon ya da dal olarak saklanıyor. Altyapıda araştırmacı kontrol noktalarıyla birleştirilebilir iş akışı becerileri, isteğe bağlı barındırılan veri servisleri (persona havuzları, 'point-in-time' garantili olay kaynakları), denetlenebilirlik için grounding ledger, versiyon manifestosu ve olaylar tablosu var. Çıktı panel verisi; her ajanın yörüngesi ve her toplam metrik DuckDB üzerinde düz SQL ile sorgulanabiliyor. Kurulum pip install socioverse2 ya da depodan geliştirici bağımlılıklarıyla yapılıyor; API anahtarı olmadan deterministik bir demo çalıştırılabiliyor. Lisans Apache-2.0, Python 3.11 ve üzeri; GitHub'da yaklaşık 29 yıldız ve 4 fork ile Aralık 2026 itibarıyla erken aşamada. Öncülü SocioVerse (Nisan 2025) 10 milyon gerçek kullanıcı havuzu üzerinde bir 'dünya modeli' tanıtmıştı; bu sürüm boylamsallık ve denetlenebilirliği öne çıkarıyor.

## Key Points

- Apache-2.0, Python 3.11+, PyPI'da socioverse2; arXiv teknik raporu 2609.24911 (Eylül 2026), v0.2.0 açık kaynak 25 Eylül 2026.
- Boylamsal panel: her ajan her adımda bir satır; çıktı DuckDB'de panel, metrics ve events tabloları.
- Branch mekanizması: müdahale sonrası dal, öncesini LLM çağrısı olmadan yeniden oynatıyor → tedavi/kontrol çifti.
- Müdahale tipleri: zamanlanmış olay ya da bilgi yayını; gözlemden önce tetikleniyor.
- Denetlenebilirlik: grounding ledger, versiyon manifestosu ve olaylar tablosu.
- API anahtarı olmadan deterministik demo (scripted davranış modeli) ile çalıştırılabiliyor.
- Erken aşama: ~29 yıldız, 4 fork; öncülü SocioVerse (2025-04) 10 milyon kullanıcı havuzuna dayanıyordu.
- Sınırlılık: 'sentetik toplum' geçerliliği doğrulanmamış; çerçeve hipotez üretimi için güçlü, kanıt için zayıf.

## Turkey Context

Türkiye'de politika yapımında ön-test kültürü zayıf: bir düzenleme genellikle pilot, saha deneyi ya da etki analizi olmadan ulusal ölçekte uygulanıyor, sonra 'beklenmeyen sonuçlar' tartışılıyor. SocioVerse2 tarzı bir çerçeve, dikkatli kalibre edilirse iki alanda işe yarayabilir. Birincisi bilgi ve dezenformasyon müdahaleleri: 'Bu medya okuryazarlığı kampanyası yayına girerse altı ay sonra enformasyon ortamı nasıl değişir?' sorusunu simüle etmek, seçim öncesi bilgi operasyonlarına karşı planlamada ön-test aracı olabilir. İkincisi sosyal politika: asgari ücret, sosyal yardım ya da eğitim reformlarının dağıtımsal ve tutumsal etkilerini önceden görmek. Ama Türkiye'nin yüksek kutuplaşması, güçlü lider kimliği ve etnik/dini eksenlerin iç içe geçmesi ajan davranış modelinin kalibrasyonunu özellikle zorlaştırıyor; ajan popülasyonu TÜİK dağılımlarına ve gerçek parti tercihi örüntülerine kalibre edilmedikçe simülasyon, araştırmacının kendi varsayımlarını yüksek çözünürlükte geri yansıtır. İkinci ve daha ciddi sorun meşruiyet: 'sentetik toplum' çıktısı bir bakanlığın düzenleyici etki analizine girdiğinde, vatandaşın itiraz edebileceği bir veri üretilmemiş oluyor — çünkü ortada katılımcı yok. KVKK açısından kişisel veri işlenmese de, karar alma sürecinde hesap verebilirlik açısından boşluk doğuyor. Bu nedenle çerçevenin Türkiye'de kullanımı ancak üç koşulla savunulabilir: saha deneyi ya da doğal deneyle birlikte doğrulama, senaryo varsayımlarının açık yayımlanması ve simülasyon çıktısının 'kanıt' değil 'hipotez üretici' olarak etiketlenmesi. Aksi halde düşük maliyetli olduğu için tercih edilen bir araç, politika tartışmasını veri yerine model tercihine kaydırır. Ayrıca açık kaynak lisans (Apache-2.0) olumlu bir işaret ama model ağırlıkları ve persona havuzları ayrı lisanslara tabi; kurumsal kullanımda bu ayrım denetlenmezse 'açık kaynak' etiketi, kalibrasyonu şeffaf olmayan bir kutuyu meşrulaştırır. Bu denetim, böyle bir çerçevenin Türkiye'de kamu kurumlarında kullanılabilmesinin ön koşulu.

## 🏷 Retorik Roller

- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🏛 İlgili Kurum/Kişiler
- [[entities/github-com.md|Github Com]]

---
type: raw_article
title: 'AI-Augmented Surveys: Leveraging Large Language Models and Surveys for Opinion
  Prediction'
description: Ulusal temsili anketler kamuoyunu izliyor, ama her yıl yalnızca sınırlı
  sayıda soru soruyorlar; bu da tarihsel değişimi yakalama kapasitelerini daraltıyor.
  Kim ve Lee bu boşluğu doldurmak için, tekrar...
resource: https://journals.sagepub.com/doi/10.1177/00811750261506352
tags:
- kurator
- akademik
- genel
- high
timestamp: '2026-12-03T06:00:20Z'
source_file: 2026-12-02_batch-user-links-1-ai-augmented-surveys.json
category: AKADEMİK ÖZEL; KURATOR; GENEL
priority: high
published: '2026-11-28'
---

# AI-Augmented Surveys: Leveraging Large Language Models and Surveys for Opinion Prediction

**Author(s):** Junsol Kim; Byungkyu Lee

**Published:** 2026-11-28

**Source:** [https://journals.sagepub.com/doi/10.1177/00811750261506352](https://journals.sagepub.com/doi/10.1177/00811750261506352)

## Summary

Ulusal temsili anketler kamuoyunu izliyor, ama her yıl yalnızca sınırlı sayıda soru soruyorlar; bu da tarihsel değişimi yakalama kapasitelerini daraltıyor. Kim ve Lee bu boşluğu doldurmak için, tekrarlanan kesitsel anketlerdeki eksik yanıtları tahmin eden bir büyük dil modeli (LLM) çerçevesi geliştiriyor. Çerçevenin teknik özü, sorular, katılımcılar ve anket dönemleri için ayrı ayrı gömme vektörleri (embeddings) üretip bunları modele beslemek — yani model, 'kim, ne zaman, hangi soruya' üçlüsünü birlikte temsil ederek yanıtı öngörüyor. Yazarlar LLM'lerin anket araştırmasına iki yeni uygulamasını tanıtıyor: birincisi geriye dönük tahmin (retrodiction), yani yıl düzeyinde eksik kalmış görüşlerin tahmini; ikincisi sorulmamış görüş tahmini (unasked opinion prediction), yani tamamen eksik olan görüşlerin tahmini. Veri, 1972-2021 General Social Survey (GSS) arşivi. LLM temelli modeller, maskelenmiş GSS görüşlerini çapraz doğrulamada ve GSS'in o soruyu sormadığı yıllarda başka kuruluşların ölçtüğü kamuoyu verilerine karşı güçlü performans gösteriyor; yani tahminler dışsal bir ölçütle de doğrulanabiliyor. Bu kapasite, kayıp eğilimlerin geri kazanılmasını ve kamu tutumlarının ne zaman değiştiğinin tespit edilmesini mümkün kılıyor: yazarların verdiği örnek, eşcinsel evliliğe desteğin yükselişi. Buna karşılık sorulmamış görüş tahmininde performans mütevazı kalıyor (en iyi model Alpaca-7B ile AUC 0,701) — bu, hiç insan yanıtı olmayan tamamen yeni bir soruda modelin spekülasyona daha fazla yaklaştığını gösteriyor. Yazarlar ayrıca modellerinin hangi koşullarda yerleşik kıyas ölçütlerini (benchmark) geçtiğini, hangi görüşlerin ve katılımcıların daha öngörülebilir olduğunu ve yaklaşımın LLM'lerin tahminleri homojenleştirme eğilimini azaltıp azaltmadığını inceliyor. Pratik bir bulgu: eksik veri doldurmada performans, eksikliğin oranından ve eksiklik mekanizmasından bağımsız olarak tutarlı biçimde yüksek; 50 soru ile bile makul bir AUC (0,83) elde edilirken, kazanç 200 soruda zirve yapıyor (0,88). Yazarların çıkarımı, yanıt oranlarının düştüğü bir dönemde bu kapasitenin anket yıpranmasına (attrition) karşı kullanılabileceği ve anketlerin soru sayısının kısıtlılığını yumuşatabileceği yönünde: bin katılımcıya aynı on soruyu sormak yerine yirmi soruyu dağıtıp her birine on soru sormak ve kalan on yanıtı modelle çıkarsamak mümkün. Çalışmanın en ilgi çekici kuramsal iddiası ise kişisel görüşün sanıldığı kadar 'kişisel' olmadığı: görüşlerin öngörülebilirliği, insanların toplumsal bağlamlarına gömülü olduğunu gösteriyor. Sonuç, LLM'ler ile anketlerin birbirini karşılıklı olarak güçlendirdiği tezi: LLM'ler anketin potansiyelini genişletiyor, anketler de LLM'leri insan görüşlerini simüle etmek üzere kalibre ediyor.

## Turkey Context

Türkiye'de barometre geleneği güçlü ama tarihsel süreklilik zayıf: TÜİK'in araştırmaları, üniversite araştırma merkezlerinin (ör. Bilgi'deki merkezler, Koç, Sabancı) düzenli anketleri ve özel şirketlerin aylık siyasal barometreleri var, fakat panel/timeseries sürekliliği olan soru setleri sınırlı; soru formları seçim dönemlerine göre değişiyor ve 'geçmişte ne düşünülüyordu' sorusu çoğu zaman yalnızca hatırlanan anketlerle yanıtlanıyor. Bu çalışma Türkiye bağlamında iki yönlü anlamlı. Birincisi retrodiction: 2002 sonrası dönemde laiklik, Kürt meselesi, AB üyeliği, kadın istihdamı gibi konularda tutum değişiminin kırılma noktalarını geriye dönük yeniden kurmak, arşivde sürekliliği olmayan soru setleriyle mümkün olanın ötesine geçebilir. İkincisi ve daha kritik olanı, etik ve siyasal risk: model, katılımcının paylaşmak istemediği görüşleri de tahmin edebildiğini gösteriyor — otoriterleşen bir bağlamda hassas sorulara (etnik kimlik, din, siyasal tercih) verilmeyen yanıtların çıkarsanması, gözetim ve mahremiyet açısından ağır sonuçlar doğurabilir. Yazarların kendisi de yüksek riskli kararlar için doğrudan kullanılmaması uyarısını yapıyor; Türkiye'de böyle bir teknolojinin araştırma etiği kurulları ve KVKK çerçevesinde nasıl düzenleneceği sorusu şimdiden gündeme gelmeli. Üçüncü bir nokta: yazarların bulgusu, yüksek SES'li, beyaz ve güçlü partizan katılımcıların daha öngörülebilir olduğu; düşük öngörülebilirlik marjinal gruplarda toplanıyor. Türkiye'de bu, 'ortalamaya yakın seçmen' tahminlerinin iyi çalışırken, Alevi, Kürt, Roman, mülteci gibi azınlık grupların görüşlerinin modelde daha kötü temsil edilmesi riskini ima ediyor — yani modelin en çok ihtiyaç duyulan yerde en zayıf olduğu bir asimetri. Ders tasarımı açısından: yöntem derslerinde 'anket verisiyle LLM eğit' egzersizi için hazır bir şablon; aynı zamanda veri etiği tartışması için mükemmel bir vaka, çünkü teknoloji hem bilimsel olarak umut verici hem de kötüye kullanıma açık. Yüksek öncelikli.

---

## 🔗 İlgili Bağlantılar
### 🏛 İlgili Kurum/Kişiler
- [[entities/journals-sagepub-com.md|Journals Sagepub Com]]

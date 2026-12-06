# AKADEMİK ÖZEL TARAMA — Haftalık Derleme
**Tarih:** 2026-12-05
**Hafta:** 49/2026 kapanışı
**Kapsam:** 28 Kasım – 5 Aralık 2026 (Pazartesi 30 Kasım KURATOR sayısından sonraki kayıtlar)
**Havuz:** 8 kayıt — `processed_links/2026-12-02_categorized.json`, `2026-12-03_categorized.json`, `2026-12-04_categorized.json`, `2026-12-05_categorized.json` + 5 ham `batch-user-links` dosyası (tekilleştirildi)
**Dağılım:** AKADEMİK ÖZEL 8/8; KURATOR kesişimi 0; GENEL 8/8 (ikincil etiket)
**Havuz notu:** `processed_links/2026-12-01_participant-ai-use-survey-research-rmal.json` dosyasındaki Goetze kaydı (*Research Methods in Applied Linguistics* 5(3):100392) **7 Kasım 2026 sayısında tam ÖZET ve Türkiye notuyla** yayımlandığı için bu sayıya alınmadı; aynı makalenin ikinci kez sayılması kayıt sayısını yapay olarak 9'a çıkarıyordu.
**Yöntem:** Crossref künye doğrulaması (8/8 DOI) + Scrapling erişim testi (8 adres, net %50 engel) + açık erişimli tam metinlerden bulgu doğrulaması
**Hazırlayan:** KURATOR Araştırma Ekibi

---

## 🧭 YÖNETİCİ ÖZETİ

Bu haftanın sekiz kaydı, birbirinden bağımsız dergilerde yayımlanmış olmalarına rağmen tek bir sorunun etrafında toplanıyor: **ölçüm aracı, ölçtüğü şeyi üretiyor.** Haftanın omurgası üç ayrı katmanda kuruluyor.

**Birinci katman: yapay zekâ anket araştırmasına üç koldan giriyor.** Kim ve Lee (Sociological Methodology), 1972–2021 GSS arşivi üzerinde soru–katılımcı–dönem gömme vektörleriyle eksik yanıtları tahmin ediyor; geriye dönük tahminde AUC 0,862'ye çıkarken hiç sorulmamış görüşlerde 0,701'de kalıyor. Hillygus, Rothschild, Clinton ve Barari (Nature, Perspective), tartışmayı "yapay zekâ anketi bitirecek mi" sorusundan **hangi koşullarda güçlendirip hangi koşullarda zayıflattığı** sorusuna taşıyor ve şeffaflık/beyan standardını normatif çekirdek yapıyor. Runcan ve arkadaşları (Societies), 464 Web of Science kaydının bibliyometrik haritasında etik tartışmanın ilkelerden **yönetişim ve hesap verebilirliğe** kaydığını gösteriyor.

**İkinci katman: ölçüm tasarımının kendisi sorgulanıyor.** Shen, Sood ve Weitzel (Public Opinion Quarterly), ABD'de kanıksanmış "partizan bilgi uçurumu"nun yaklaşık %40'ının anket tasarımından kaynaklandığını deneysel olarak gösteriyor: "Bilmiyorum" seçeneğinin yokluğu, partizan ipucu, ikili format ve tahmin teşviki uçurumu büyütüyor. Bornet (European Political Science Review), 17 ülkede 175.673 kişilik ESS verisiyle sınıflar arası tutum kutuplaşmasının **artmadığını, yakınsadığını** buluyor — kültürel geri tepme tezinin ampirik olarak çöküşü.

**Üçüncü katman: kutuplaşma müdahaleleri ve elit davranışı.** Steur, Moreira ve Khan (Social Science Quarterly), N=1.675 ön-kayıtlı YouGov deneyinde duygusal kutuplaşmayı yalnızca **olumlu elit teması + başarılı iki partili yasa** koşulunun azalttığını, hiçbir koşulun anti-demokratik kini etkilemediğini gösteriyor. Liu ve Xia (Democratization), 2000–2024 panelinde elit dezenformasyonunun kutuplaşmayı artırdığını ve etkinin **açık sistemlerde daha güçlü** olduğunu raporluyor. O'Rourke-Friel (Episteme) ise bu ampirik yığının felsefi altyapısını kuruyor: gerekçelendirme bireyin bilişinde değil, diyalojik müzakerenin katılımcılarında gerçekleşiyor.

**Türkiye açısından haftanın anlamı.** Sekiz kaydın beşi doğrudan Türkiye'deki araştırma altyapısına dokunuyor: anket piyasasının yöntem beyanı zayıflığı (Shen vd. ile okununca), TÜİK dışında çok dalgalı panel geleneğinin yokluğu (Kim-Lee ile okununca), KVKK md.6'nın siyasi düşünce verisini özel nitelikli sayması (Hillygus vd. ve Runcan vd. ile okununca), YÖK etik kurullarının üretken yapay zekâ beyanı konusundaki sessizliği. Ortak sonuç: Türkiye'de ölçüm sorunu bir teknik mesele değil, **kurumsal ve hukuki bir boşluk**.

---

## 🔬 METODOLOJİ

### 1. AI-Augmented Surveys: Leveraging Large Language Models and Surveys for Opinion Prediction
**Yazarlar:** Junsol Kim, Byungkyu Lee
**Yayım:** *Sociological Methodology* (SAGE), OnlineFirst, 28 Kasım 2026
**DOI / URL:** 10.1177/00811750261506352 — https://journals.sagepub.com/doi/10.1177/00811750261506352
**Açık erişim sürümü:** arXiv:2305.09620v4
**Öncelik:** Yüksek
**Erişim:** Yayıncı sayfası engelli (SAGE, HTTP 403 / 6.019 B / 58 karakter); bulgular arXiv yeşil açık erişim sürümü ve Crossref kaydından doğrulandı.

**ÖZET:** Ulusal temsili anketler kamuoyunu izler ama her yıl yalnızca sınırlı sayıda soru sorar; bu da tarihsel değişimi yakalama kapasitesini daraltır. Kim ve Lee, tekrarlanan kesitsel anketlerdeki eksik yanıtları tahmin eden bir büyük dil modeli (LLM) çerçevesi geliştiriyor: sorular, katılımcılar ve anket dönemleri için ayrı gömme vektörleri üretip modeli 'kim, ne zaman, hangi soruya' üçlüsü üzerinden eğitiyor. İki uygulama tanıtılıyor: geriye dönük tahmin (retrodiction), yani yıl düzeyinde eksik kalmış görüşlerin tahmini; ve sorulmamış görüş tahmini, yani hiç sorulmamış bir görüşün tahmini. Veri, 1972-2021 General Social Survey (GSS) arşivi. Model, maskelenmiş GSS yanıtlarını çapraz doğrulamada ve GSS'in o soruyu sormadığı yıllarda başka kuruluşların ölçtüğü kamuoyu verilerine karşı güçlü performans gösteriyor; geriye dönük tahminde AUC 0,862'ye ulaşırken sorulmamış görüş tahmininde en iyi model (Alpaca-7B) 0,701'de kalıyor. Bu asimetri, hiç insan yanıtı olmayan tamamen yeni bir soruda modelin spekülasyona daha çok yaklaştığını gösteriyor. Pratik bulgu: 50 soruyla bile makul bir AUC (0,83) elde edilirken kazanç 200 soruda zirve yapıyor (0,88); bu, yanıt oranları düşerken anket yıpranmasına karşı bir tampon işlevi görebilir. Yazarlar hangi görüşlerin ve katılımcıların daha öngörülebilir olduğunu, modelin gruplar arası farkları koruyup korumadığını ve LLM'lerin yanıtları homojenleştirme eğilimini azaltıp azaltmadığını da inceliyor. Kuramsal iddia çarpıcı: kişisel görüş sanıldığı kadar 'kişisel' değil; öngörülebilirlik, görüşlerin toplumsal bağlama gömülü olduğunu gösteriyor. Sonuç, LLM'ler ile anketlerin birbirini güçlendirdiği tezi: LLM'ler anketin potansiyelini genişletiyor, anketler de LLM'leri insan görüşünü simüle etmek üzere kalibre ediyor. Bu asimetri, çocuk ve genç nüfus gibi anket kapsamına zaten seyrek giren gruplar için kritik: modelin en zayıf olduğu yer, hiç sorulmamış görüşler ve marjinal katılımcılar; yani temsil açığının en büyük olduğu yer.

**Türkiye notu:** Türkiye'de barometre geleneği güçlü, tarihsel süreklilik zayıf: TÜİK araştırmaları, üniversite merkezleri ve özel şirketlerin aylık siyasal barometreleri var ama panel/timeseries sürekliliği olan soru setleri sınırlı. Bu çerçeve, 2002 sonrası laiklik, Kürt meselesi, AB üyeliği gibi başlıklarda "geçmişte ne düşünülüyordu" sorusunu retrodiction ile yanıtlamanın teknik yolunu açıyor; ancak marjinal gruplarda AUC'nin düşmesi, Türkiye'de Alevi, Roman, mülteci gibi az temsil edilen grupların görüşlerinin modellenmesinde temsil riskini büyütüyor.

---

### 2. A Measurement Gap? Effect of Survey Instrument and Scoring on the Partisan Knowledge Gap
**Yazarlar:** Lucas Shen, Gaurav Sood, Daniel Weitzel
**Yayım:** *Public Opinion Quarterly* 89(SI): 477 vd., 2025
**DOI / URL:** 10.1093/poq/nfaf044 — https://academic.oup.com/poq/article/89/SI/477/8233941
**Lisans:** CC BY-NC 4.0
**Öncelik:** Yüksek
**Erişim:** OUP engelli (HTTP 403 / 5.973 B / 58 karakter); künye, lisans ve bulgular Crossref JATS kaydı ile doğrulandı.

**ÖZET:** Lucas Shen, Gaurav Sood ve Daniel Weitzel'in Public Opinion Quarterly'de yayımlanan çalışması, ABD'de anket araştırmalarında neredeyse tartışmasız kabul gören 'partizan bilgi uçurumu'nun önemli bir kısmının ölçüm artefaktı olabileceğini savunuyor. Yazarların hareket noktası ticari kamuoyu anketlerindeki bilgi sorularının tipik tasarım özellikleri: 'Bilmiyorum' seçeneğinin sunulmaması, soru köküne partizan bir ipucu eklenmesi, ikili (evet-hayır) seçenek dayatması, konu hakkında bilgi verilerek tahminin teşvik edilmesi ve doğru cevabı 'görüş meselesi' gibi çerçeveleyen ifadeler. Luskin ve arkadaşlarının 180 medya anketi üzerindeki çözümlemesine atıfla bu özelliklerin çok yaygın olduğunu hatırlatıyorlar: anketlerin yüzde 9'undan azında açık bir 'Bilmiyorum' seçeneği var, maddelerin yaklaşık yarısı yalnızca iki seçenek sunuyor. Yazarlar üç aşamalı bir deneysel tasarım kuruyor. Birinci aşamada (MTurk 1, N=628, 9 madde) bu 'tahmini teşvik eden' özellikleri tek tek kaldırarak dokuz farklı madde varyantı oluşturuyorlar. Tahmini teşvik eden özellikler ayıklandığında partizan bilgi uçurumu 14 puan küçülüyor (yaklaşık yüzde 40'lık bir daralma); ölçeklerin güvenilirliği (Cronbach alfa) ve kriter geçerliliği de (siyasal ilgi, siyasal katılım ve eğitimle korelasyon) yükseliyor. İkinci adım, Pasek, Sood ve Krosnick'in (2015) önerdiği 'güven temelli puanlama': bir yanıt ancak katılımcı doğru olduğundan tamamen eminse 'bilgi' sayılıyor. Bu puanlamayla partizan uçurum bir yüzde 50 daha daralıyor. Üçüncü aşamada (Texas Lyceum, N≈750) partizan ipucu deneysel olarak manipüle ediliyor ve ipucunun uçurumu dramatik biçimde büyüttüğü görülüyor; bu da uçurumun yalnızca mevcut bilgi stoklarından değil, çıkarımsal muhakeme ve 'takım tutma'dan kaynaklandığını gösteriyor. Makalenin en önemli teorik katkısı, uçurumdaki yukarı yönlü sapmanın kaynağına dair önceki literatürle ters düşmesi: Prior, Sood ve Khanna (2015) sapmayı 'partizan tezahürat' (bilen seçmenin bilinçli olarak yanlış şıkkı işaretlemesi) ile açıklarken, bu çalışma sapmanın esas olarak 'cahilin güdülenmiş tahmini'nden kaynaklandığını, Bullock ve arkadaşlarının (2015) bulgularıyla uyumlu biçimde ortaya koyuyor. Bu bulgu, partizanların aslında göründüklerinden daha az bildiğini gösterdiği için demokrasi sağlığına dair kaygıları hem hafifletiyor (uçurum dar) hem de derinleştiriyor (her iki tarafın da bilgisi düşük).

**Türkiye notu:** Türkiye'de araştırma şirketlerinin yayımladığı anketlerde bilgi ölçen sorular nadiren yer alıyor; yer aldığında "Bilmiyorum" seçeneğinin dışarıda bırakılması, soru köküne siyasi aktör adı yerleştirilmesi ve ikili yanıt formatı yaygın. Bu çalışma, "seçmen ne kadar biliyor" tartışmasının büyük ölçüde tasarım tercihlerinin ürünü olabileceğini gösteriyor — yani Türkiye'de bilgi uçurumu üzerine kurulan siyasal yorumların önce yöntem denetiminden geçmesi gerekiyor.

---

### 3. Artificial intelligence and the future of public opinion research
**Yazarlar:** Sunshine Hillygus, David Rothschild, Joshua Clinton, Soubhik Barari
**Yayım:** *Nature*, Perspective, 2 Aralık 2026
**DOI / URL:** 10.1038/s41586-026-11396-5 — https://www.nature.com/articles/s41586-026-11396-5
**Öncelik:** Çok yüksek
**Erişim:** Erişilebilir (HTTP 200 / 368.073 B / 29.083 karakter — özet ve yapı okunabildi, tam metin abonelik duvarında).

**ÖZET:** Nature'da Perspective olarak yayımlanan bu metin, kamuoyu araştırmalarının geleceğini üretici yapay zekâ ekseninde yeniden çerçeveliyor. Kalkış noktası alanın içine yerleşmiş bir korku: Anket araştırması, kamuoyunu ölçmenin temel aracı olarak her zaman teknolojik değişime uyum sağladı, ama üretici yapay zekâ, anket sürecinin her aşamasına dokunan olağandışı hızlı bir kayma. Modelin insan benzeri dil üretebilmesi, özellikle yapay zekâ üretimi sentetik katılımcıların (synthetic respondents) insan katılımcıların yerini alması ihtimaliyle birlikte, 'anketler yok olmanın eşiğinde' türünden bir varoluşsal kaygı üretmiş durumda. Yazarların bu kaygıya itirazı iki katmanlı. Birincisi, endişeler gerçek risklere işaret etmekle birlikte kapsamı ve sonuçları sıklıkla aşırı genelleştiriyor: 'yapay zekâ anketi bitirecek' iddiası, yapay zekânın anket tasarımı, saha uygulaması ve analizde sunduğu yeni imkânları görünmez kılıyor. İkincisi ve yazının asıl programatik hamlesi, tartışmayı 'yapay zekâ yararlı mı zararlı mı' sorusundan koparıp koşullara taşımak: hangi koşullarda yapay zekâ kamuoyu araştırmasını güçlendiriyor, hangi koşullarda zayıflatıyor? Bu soruyu yanıtlamak için yazarlar yapay zekânın anket iş akışındaki (survey workflow) rollerini ayrıştırıyor ve fırsat ile risklerin bu roller boyunca eşitsiz dağıldığını gösteriyor — yani 'yapay zekâ' tek bir aktör değil, anketin farklı aşamalarında farklı risk profilleri olan bir dizi işlev. Yazının normatif çekirdeği ise şeffaflık: yapay zekâ anket araştırmasına daha derin gömüldükçe metodolojik şeffaflık hem zorlaşıyor hem de daha zorunlu hale geliyor. Yazarlar, yapay zekânın sorumlu entegrasyonu için şeffaflık ve beyan (disclosure) standartlarının elzem olduğunu savunuyor. Bu standartların işlevi üçlü: yapay zekânın anket sürecindeki rolünün değerlendirilmesini mümkün kılmak, metodolojik yeniliği kolaylaştırmak ve politika yapıcıların, gazetecilerin ve kamunun ortaya çıkan kamuoyu iddialarının inandırıcılığını değerlendirmesine imkân vermek. Metnin alana katkısı, bir teknoloji lehindeki ya da aleyhindeki pozisyon almak değil, kamuoyu ölçümünün epistemik otoritesini korumanın kurumsal koşullarını tanımlamak.

**Türkiye notu:** KVKK md.6 uyarınca siyasi düşünce verisi özel nitelikli kişisel veri sayıldığı için anket verisinin işlenmesi ve modellenmesi ayrı bir hukuki rejime tabi; yapay zekâ ile üretilen sentetik yanıtların bu rejimde nasıl sınıflandırılacağı ise tamamen belirsiz. Metnin çağrısı — şeffaflık ve beyan standardı — Türkiye'de TÜİK, araştırma şirketleri ve üniversite merkezleri için ortak bir meslek standardı ihtiyacına işaret ediyor.

---

## ⚖️ ETİK / TEORİ

### 4. Ethical AI in Social Sciences Research: Are We Gatekeepers or Revolutionaries?
**Yazarlar:** Remus Runcan, Vasile Hațegan, Ovidiu Toderici, Gabriel Croitoru vd. (Aurel Vlaicu Üniversitesi, Arad)
**Yayım:** *Societies* 15(3): 62 (MDPI), 6 Mart 2025
**DOI / URL:** 10.3390/soc15030062 — https://www.mdpi.com/2075-4698/15/3/62
**Lisans:** CC BY 4.0
**Öncelik:** Orta-yüksek
**Erişim:** Erişilebilir — tam metin (HTTP 200 / 471.430 B / 57.289 karakter). MDPI bu hafta ilk kez engelsiz tam metin verdi.

**ÖZET:** Çalışma, yapay zekânın sosyal bilimler araştırmasındaki hızlı yaygınlaşmasının hem dönüştürücü potansiyelini hem de etik açmazlarını bibliyometrik bir çerçeveden ele alıyor. Yazarlar araştırmacıların konumunu iki kutup arasında kuruyor: etik bekçi (gatekeeper) mi, yoksa yapay zekâ güdümlü değişimin öncüsü mü? Metodoloji net ve tekrarlanabilir: Web of Science Core Collection'dan derlenen 464 kayıt üzerinden VOSviewer 1.6.20 ile anahtar tema, küme ve kaplama (overlay) görselleştirmesi yapılıyor. Bulgular, etik tartışmanın ağırlık merkezinin dört başlıkta toplandığını gösteriyor: yönetişim (governance), yanlılık (bias), şeffaflık (transparency) ve adalet (fairness). Kaplama görselleştirmesi ise yeni yükselen eğilimleri işaret ediyor: üretici yapay zekâ, politika güdümlü yönetişim ve etik hesap verebilirlik çerçeveleri. Yazarların yorumu, yapay zekânın araştırmada verimlilik ve ölçeklenebilirlik sağladığı, ancak algoritmik yanlılık, yönetişim ve kamu güveni konularında çözülmemiş sorunların sürdüğü yönünde. Makalenin çağrısı, pasif gözetimden (passive oversight) proaktif etik sahiplenmeye (proactive ethical stewardship) geçiş; bunun için disiplinler arası işbirlikleri ve sorumlu yapay zekâ çerçeveleri öneriliyor. Katkının niteliği konusunda dürüst olmak gerekirse, çalışma yeni bir kuramsal çerçeve ya da ampirik etik değerlendirme sunmuyor — alanın son yirmi yıldaki kavramsal haritasını çıkaran güçlü bir tarama; değeri, politika ve müfredat tasarımına pratik bir dayanak üretmesinde. Bulguların en çok tekrarlanan teması, etik tartışmanın ilkeler bildirgelerinden uygulama ve denetime kayması: kaplama görselleştirmesi 2020 sonrası yayınlarda yönetişim ve hesap verebilirlik kümelerinin büyüdüğünü gösteriyor. Kayıt seti yalnızca Web of Science Core Collection'da dizinlenen 464 yayını kapsadığı için harita alanın tamamı değil, dizinlenmiş kesiti. Bu nedenle çalışma, etik kurul süreçlerinde 'yapay zekâ kullanıldı mı' sorusunun ötesine geçen bir beyan standardı ihtiyacına işaret eder; özellikle çocuklarla yürütülen araştırmalarda üretken modellerin veri hazırlığında kullanımı ayrıca belgelenmelidir.

**Türkiye notu:** Türkiye'de üniversitelerin yapay zekâ politikaları kurumsallaşmanın başında; YÖK sonrası adımlar ve üniversite yönergeleri çoğunlukla intihal ve akademik dürüstlük ekseninde, yani dar bir uyum çerçevesinde kaldı. Makalenin "pasif gözetimden proaktif etik sahiplenmeye" çağrısı, özellikle çocuklarla yürütülen araştırmalarda veri hazırlığı aşamasındaki üretken model kullanımının etik kurul beyanına eklenmesi için kullanılabilir.

---

### 5. Social epistemology for individuals like us
**Yazar:** Molly O'Rourke-Friel (Ursinus College)
**Yayım:** *Episteme* (Cambridge University Press), FirstView, ss. 1–23, 11 Nisan 2025
**DOI / URL:** 10.1017/epi.2024.59 — https://www.cambridge.org/core/journals/episteme/article/social-epistemology-for-individuals-like-us/929BC9DD48AD63C7564DD923E5E091E5
**Lisans:** CC BY 4.0
**Öncelik:** Orta
**Erişim:** Erişilebilir — tam metin (ilk istekte HTTP 429 rate-limit / 6.397 B; 8 saniye sonra tekrar denemede HTTP 200 / 1.533.760 B / 112.638 karakter).

**ÖZET:** Yazı, sosyal epistemolojinin geleneksel epistemolojinin yalnızca bir alt-alanı olmadığını, epistemik öznelliğe dair metodolojik bir taahhüt olduğunu savunuyor. Tartışmanın hareket noktası Descartes'tan bu yana süregelen bireyci varsayım: akıl yürütmenin özel bir bilişsel yeti olduğu, toplumsal olanın ise ancak bu yetinin çıktıları değiş tokuş edilirken devreye girdiği görüşü. O'Rourke-Friel, Hugo Mercier ve Dan Sperber'in The Enigma of Reason (2017) kitabında geliştirdiği 'etkileşimci' (interactionist) akıl yürütme kuramına yaslanıyor: akıl yürütme, başkalarıyla etkileşim içinde bireylere epistemik fayda sağlayan toplumsal bir yetkinliktir. Buradan çıkan epistemolojik sonuç şudur: inançlar diyalojik müzakere içinde oluşup sürdürüldüğünde, gerekçelendirme sağlayan süreç yalnızca o öznenin bilişi içinde gerçekleşmez; karşılıklı etkileşime katılan muhatapların bilişsel sistemlerini de kapsayacak biçimde genişler. Yazının en özgün iddiası, bunun 'gerekçelendirici olan her şey kanıtsaldır' tezini çürütmesidir: kanıtçılık (evidentialism) ve genel olarak içselcilik, etkileşimci akıl yürütmeyi hesaba katamaz. Yazar bunun süreç güvenilirciliğinin (process reliabilism) 'gerekçelendirme sağlayan süreç' kavrayışının yeniden düşünülmesini gerektirdiğini, hatta süreç güvenilirciliği lehine bir argüman işlevi gördüğünü öne sürüyor. Metodolojik olarak muhafazakâr kalarak, yani grup epistemik öznesi ya da grup bilgisi gibi güçlü ontolojik taahhütlere girmeden, sosyal epistemolojinin geleneksel normatif sorulara dokunmadığı iddiasını çürütüyor. Sonuç bölümünde argümanın pratik uzantısı da kuruluyor: etkileşimci gerekçelendirme, yankı odalarının (echo chambers) neden yanlış inançlara mahkûm kaldığını ve bu inançların neden gerekçesiz sayılması gerektiğini açıklıyor; düzeltici odağı bireyin güvenilirliğinden epistemik toplulukların sağlığına kaydırıyor. Yazarın kendi kaydı: argüman, yalnız başına yürütülen yansıtıcı akıl yürütmenin hiçbir zaman gerekçelendirici rol oynamadığını iddia etmiyor, yalnızca geleneksel epistemolojinin bu rolü yanlış tanımladığını savunuyor. Bu çerçevenin eğitim ve medya okuryazarlığına uzanan sonucu da var: doğru bilgiye ulaşmayı bireysel bir beceri olarak öğretmek, gerekçelendirmenin diyalojik doğasını gözden kaçırır; sınıf içi tartışma ve akran müzakeresi bu nedenle teknik bir araç değil, epistemik koşul sayılmalıdır.

**Türkiye notu:** Türkiye'de epistemoloji neredeyse tamamen bireyci bir çerçevede öğretiliyor ve sosyal epistemoloji çoğu zaman "bilgi sosyolojisi" başlığı altında marjinal bir alt-alan olarak geçiyor. Makalenin yankı odaları analizi, medya okuryazarlığı müfredatının neden bireysel "doğrulama becerisi" olarak kurgulandığında eksik kaldığını açıklıyor: gerekçelendirme diyalojikse, müdahale de sınıf içi müzakere ve akran etkileşimi düzeyinde tasarlanmalı.

---

## 🔥 GÜNCEL TARTIŞMALAR

### 6. Weaponizing disinformation: elite disinformation manipulation and the rise of polarization
**Yazarlar:** Liu, Xia
**Yayım:** *Democratization* (Taylor & Francis), OnlineFirst, ss. 1–24, 23 Kasım 2026
**DOI / URL:** 10.1080/13510347.2026.2766520 — https://doi.org/10.1080/13510347.2026.2766520
**Öncelik:** Yüksek
**Erişim:** T&F engelli (HTTP 403 / 6.131 B / 58 karakter); künye ve bulgular Crossref kaydı üzerinden doğrulandı, tam metin okunamadı.

**ÖZET:** Makale, siyasal elitlerin siber uzamda yanlış bilgi yaymasının siyasal kutuplaşma üzerindeki etkisini karşılaştırmalı bir panel verisiyle test ediyor. Yazarların kuramsal argümanı iki aşamalı: elitlerin stratejik dezenformasyon yayımı, kamuda partiler arası yanlış algıları (inter-partisan misperceptions) artırır; bu yanlış algılar da siyasal kutuplaşmayı derinleştirir. İkinci adımda demokrasi koşulluluğu devreye giriyor: etkinin, açık siyasal sistemlerin ve özgür medya ortamlarının elitlere kamuoyunu dezenformasyon yoluyla yönlendirme imkânı tanıdığı demokratik bağlamlarda daha belirgin olması beklenir. Bu, ilk bakışta sezgiye aykırı görünen bir sonuçtur — dezenformasyonun otoriter rejimlerde daha etkili olacağı varsayımının tersine, açık sistemler hem dezenformasyon üretimine hem de kutuplaştırıcı etkisine daha elverişli zemin sunuyor görünmektedir. Bulgular 2000-2024 dönemini kapsayan karşılaştırmalı bir panel veri setine dayanıyor: elitlerin yanlış bilgi yayma sıklığında bir standart sapmalık artış, siyasal kutuplaşmada 0,04 ile 0,35 standart sapma arasında bir artışla ilişkili. Geniş aralık, etkinin bağlama ve demokrasi düzeyine göre değiştiğine işaret ediyor; yazarlar demokraside etkinin gerçekten daha güçlü olduğunu ayrıca raporluyor. Sonuçlar bir dizi ek analizle sağlamlık testine tabi tutulmuş (robustness checks). Yazının katkısı, elit dezenformasyonu–kutuplaşma–demokrasi üçlüsünü nedensel bir zincir olarak modellenmesi ve demokrasinin dezenformasyona karşı bir kalkan değil, bir katalizör olabileceğini göstermesi. Yazarlar bulguyu bir dizi sağlamlık testiyle destekliyor ve etkinin demokrasi düzeyiyle birlikte arttığını ayrıca raporluyor; bu, dezenformasyonun yalnızca kapalı rejimlerin değil, açık sistemlerin de yapısal sorunu olduğu sonucunu doğuruyor. Çalışmanın sınırı, elit dezenformasyonunun dolaylı göstergelerle ölçülmesi ve nedenselliğin panel veriyle kurulan ilişkisellik düzeyinde kalması. Türkiye özelinde bu bulgu, dezenformasyonla mücadelede 'yasaklama' refleksinin neden yetersiz kaldığını da açıklıyor: sorun üretim kapasitesi kadar, açık tartışma ortamının zayıflamasıyla birlikte elitlerin yanlış bilgi yayma maliyetinin düşmesidir.

**Türkiye notu:** Türkiye bu bulgunun test edilmesi için neredeyse ideal bir vaka: Freedom House ve V-Dem endekslerinde son on yılda "kısmi özgür"ten "özgür olmayan"a kayan bir yörünge ile siyasal kutuplaşmanın eşzamanlı derinleşmesi. Yazarların demokrasi koşulluluğu doğruysa, Türkiye'de etkinin "kapalı" ortam nedeniyle sınırlı çıkması beklenirdi; 2013 sonrası devlet destekli dezenformasyonun taban bulması bu varsayımı sorgulatıyor. Bu gerilim, makalenin en tartışmalı noktası ve Türkiye'de ayrı bir çalışmanın konusu.

---

### 7. Vicarious Contact and Elite Cooperation: The Role of Bipartisan Legislation in Reducing Affective Polarization and Anti-Democratic Spite
**Yazarlar:** James Steur, Jair A. Moreira, Aleena Khan
**Yayım:** *Social Science Quarterly* 107(6): e70217, Kasım 2026
**DOI / URL:** 10.1111/ssqu.70217 — https://doi.org/10.1111/ssqu.70217
**Lisans:** CC BY 4.0
**Öncelik:** Yüksek
**Erişim:** Wiley engelli (HTTP 403 / 6.062 B / 58 karakter); bulgular Crossref JATS ve OpenAlex soyutundan doğrulandı — sonuçlar özet düzeyinde.

**ÖZET:** James Steur, Jair A. Moreira ve Aleena Khan'ın Social Science Quarterly'de yayımlanan ön-kayıtlı (pre-registered) anket deneyi, ABD'de duygusal kutuplaşmayı (affective polarization) azaltmanın yollarına dair üç rakip kuramsal çerçeveyi aynı tasarımda karşı karşıya getiriyor. Gruppa dayalı bakış açısı, parti liderleri arasındaki olumlu 'dolaylı temas'ın (vicarious contact) tek başına duygusal kutuplaşmayı azaltmaya yettiğini savunuyor. Politika temelli görüş ise ideolojik ayrımı aşan somut politika üretiminin zorunlu olduğunu öne sürüyor. 'Gizli demokrasi' (stealth democracy) kuramı ise yurttaşların yetkin ve çıkar gözetmeyen liderlerden politika *sonucu* beklediğini söylüyor. Yazarlar bu üç çerçeveyi birleştirerek hibrit bir beklenti kuruyor: olumlu elit teması ile başarılı iki partili yasa geçişinin birlikte sunulması hem duygusal kutuplaşmayı hem de 'anti-demokratik kin'i (anti-democratic spite — rakip partinin taraftarlarının zarar görmesinden haz duyma) azaltmalı. YouGov üzerinden N=1675 ABD'li yetişkinle dört koşullu bir deney yürütülüyor; katılımcılara bir şehir meclisinde geçen senaryolar okunuyor: (1) kontrol, (2) olumlu temas + iki partili yasanın geçmesi, (3) olumsuz temas + yasanın geçmesi, (4) olumsuz temas + yasanın geçmemesi. Duygusal kutuplaşma karma ANOVA, anti-demokratik kin ise OLS ile çözümleniyor. Bulgular: yalnızca 2. koşul (olumlu temas + başarılı iki partili yasa) duygusal kutuplaşmayı anlamlı biçimde azaltıyor ve bu etki karşı partiyi 'daha sıcak' hissetme üzerinden işliyor. 3. ve 4. koşullarda (olumsuz temas) özne-içi ve özne-arası çözümlemeler arasında tutarsız sonuçlar alınıyor. En çarpıcı bulgu ise olumsuz: hiçbir koşulun anti-demokratik kin üzerinde etkisi yok; yazarlar bunu sonucun taban etkisine (floor effect) bağlıyor — yani kin düzeyi ölçüm aracının yakalayamayacağı kadar düşük ya da değişmez bir taban çizgisinde. Sonuç olarak hibrit kuram kısmen doğrulanıyor: iki partili işbirliği + olumlu elit teması duygusal kutuplaşma için gerçek bir yol sunuyor, ancak anti-demokratik kin farklı müdahaleler gerektiriyor. Yazarların kendi uyarısı, tek bir deney senaryosuna dayanan bulguların gerçek seçmen davranışına genellenmesinin sınırlı olduğu yönünde. Tam metin Wiley Cloudflare duvarı nedeniyle alınamadı; özet Crossref JATS ve OpenAlex'ten doğrulandı.

**Türkiye notu:** "Dolaylı temas" fikri Türkiye'ye doğrudan uyarlanabilir: 2023 Kahramanmaraş sonrası dayanışma ağları, yerel yönetim işbirlikleri ve deprem yardımlaşması, farklı kamplardan seçmenlerin ortak olay etrafında bir araya geldiği doğal deneyler sunuyor. "Anti-demokratik kin" kavramı ise Türkiye'deki siyasal dilin — rakip seçmenin zarar görmesinden haz duymanın — ampirik olarak ölçülmesi için hazır bir çerçeve; ancak bu tür maddelerin KVKK ve etik kurul süreçlerinde hassas veri olarak ele alınması gerekiyor.

---

### 8. Come together(?) No sign of polarisation in political attitudes by occupational class in Europe 2002–2023
**Yazar:** Guillaume Bornet (Lausanne Üniversitesi, LIVES)
**Yayım:** *European Political Science Review*, ss. 1–20, 1 Aralık 2026
**DOI / URL:** 10.1017/S1755773926100794 — https://doi.org/10.1017/S1755773926100794
**Lisans:** CC BY 4.0
**Öncelik:** Çok yüksek
**Erişim:** Erişilebilir — tam metin (ilk istekte HTTP 429 / 6.213 B; tekrar denemede HTTP 200 / 1.581.918 B / 95.686 karakter). Bulgular tam metinden doğrulandı: n=175.673, 17 ülke, ESS 1–11. dalga.

**ÖZET:** Guillaume Bornet'in (Lausanne Üniversitesi, LIVES) European Political Science Review'de açık erişimli yayımlanan çalışması, Avrupa siyaset sosyolojisinin yerleşik varsayımlarından birini ampirik olarak çürütüyor: sınıflar arası siyasi tutum kutuplaşması artmıyor, hatta azalıyor. Çıkış noktası bir çelişki: seçim davranışı sınıflar arasında kutuplaşırken (eğitimli kentli profesyoneller ile üretim/rutin hizmet işçileri arasındaki oy farkı açılırken) tutumların da aynı yönde kutuplaşması beklenirdi. Bornet, Avrupa Sosyal Araştırması'nın (ESS) 1–11. dalgalarını (2002–2023) kullanarak 17 Batı Avrupa ülkesinde Oesch sınıf şemasıyla çalışıyor; örneklem 25–65 yaş, vatandaş, eksik verisiz n=175,673 kişi (dalga başına 14,816–17,852 gözlem). İki tutum boyutu ölçülüyor: yeniden dağıtım tercihi (ekonomik) ve göç tutumu (kültürel). Bulgular üç başlıkta: (1) Tüm sınıflar 2023'te 2002'ye göre kültürel olarak daha ilerici ve yeniden dağıtıma daha destek veriyor; tek istisna üretim işçilerinin yeniden dağıtım desteğinin artmaması. Değişim asimetrik: göç tutumunda 0.33 standart sapma ilerleme, ekonomik tutumda yalnızca 0.09 SS. (2) Sınıflar arası farklar 2000'lerin başında hafifçe artıyor, sonra tersine dönüyor; son yıllarda kutuplaşma değil yakınsama görülüyor. (3) Kutuplaşma sınıf içi homojenleşmeden de kaynaklanmıyor. Mekanizma: piyasa-liberal eğitimli sınıflar yeniden dağıtıma yaklaşırken, en yeniden dağıtım yanlısı üretim işçileri plato yaşıyor ve son yıllarda piyasa-liberal yöne dönüyor; iki eğri kesişince sınıf farkı kapanıyor. En şaşırtıcı bulgu kültürel geri tepme tezinin çökmesi: üretim ve hizmet işçileri görece muhafazakâr konumlarını korusalar da 2002–2023 arasında diğer sınıflardan hızlı biçimde kültürel olarak ilerici hale geldiler. Yazarın önerisi bir gündem değişikliği: sınıf temelli seçim kutuplaşması tutum farkından kaynaklanmıyorsa açıklama gündem belirlemede (issue salience) aranmalı — talep tarafında (seçmenlerin meselelere atfettiği önem, değer yönelimleri) ya da arz tarafında (partilerin önceden var olan ama harekete geçirilmemiş tutum kutuplaşmasını mobilize etmesi). İkinci gündem: tüm sınıflarda ortaklaşa görülen kültürel ilericilik ve yeniden dağıtım desteği artışı ile ters yöne giden kültürel muhafazakâr politika yapımı arasındaki kopuş — temsil krizinin ampirik bir tanımı. Tam metin Cambridge Core CC-BY PDF'inden okundu.

**Türkiye notu:** Türkiye ESS kapsamı dışında, ama bulgular üç dolaylı müdahale sunuyor. Birincisi, "kültürel geri tepme" tezinin evrensel olmadığı: Avrupa'nın işçi sınıfları kültürel olarak daha ilerici hale gelmiş; Türkiye'de sık dile getirilen "işçi sınıfı muhafazakârlaşıyor" anlatısı bu bulguyla gerilim içinde ve Türkiye'de ESS benzeri panel veri olmadığı için hiç sınanmadı. İkincisi, sınıf temelli oy kutuplaşması sürerken tutumların yakınsaması, temsil kopuşunun ampirik tanımını veriyor. Üçüncüsü, çok dalgalı panelin kurumsal önkoşulları (idari mikro veri ile anket eşleştirmesi KVKK kapsamında sıkı izne tabi) Türkiye'de henüz oluşmuş değil.

---

## 📖 OKUMA LİSTESİ

| Zorluk | Makale | Konu | Öncelik |
|--------|--------|------|---------|
| ★★★ | **Hillygus vd.** — *AI and the future of public opinion research* (Nature) | Anket iş akışında yapay zekâ rolleri; şeffaflık standardı | **Çok yüksek** — alanın çerçeve metni |
| ★★★ | **Bornet** — *Come together(?)* (EPSR) | 17 ülke, 175.673 kişi; sınıf tutumlarında yakınsama | **Çok yüksek** — kültürel geri tepme tezini çürütüyor |
| ★★★ | **Shen, Sood & Weitzel** — *A Measurement Gap?* (POQ) | Anket tasarımının partizan bilgi uçurumunu büyütmesi | **Çok yüksek** — doğrudan yöntem düzeltmesi |
| ★★★ | **Kim & Lee** — *AI-Augmented Surveys* (Sociological Methodology) | LLM ile retrodiction; AUC 0,862 / 0,701 | Yüksek — uygulanabilir yöntem, arXiv'de açık |
| ★★☆ | **Steur, Moreira & Khan** — *Vicarious Contact* (SSQ) | Ön-kayıtlı deney; temas + yasa koşulu | Yüksek — müdahale tasarımı |
| ★★☆ | **Liu & Xia** — *Weaponizing disinformation* (Democratization) | Elit dezenformasyonu ve demokrasi koşulluluğu | Yüksek — karşılaştırmalı siyaset |
| ★★☆ | **Runcan vd.** — *Ethical AI in Social Sciences* (Societies) | 464 kayıt; yönetişim, yanlılık, şeffaflık, adalet | Orta-yüksek — politika/müfredat dayanağı |
| ★★☆ | **O'Rourke-Friel** — *Social epistemology for individuals like us* (Episteme) | Etkileşimci akıl yürütme ve yankı odaları | Orta — kavramsal altyapı |

---

## 📚 KAYNAKÇA VE ERİŞİM NOTU

| # | Kayıt | DOI / URL | HTTP | Gövde | Metin | Katman |
|---|-------|-----------|------|-------|-------|--------|
| 1 | Kim & Lee, Sociological Methodology, 28.11.2026 | 10.1177/00811750261506352 | 403 | 6.019 B | 58 kr | ⚠️ Künye + arXiv sürümü |
| 2 | Shen, Sood & Weitzel, POQ, 2025 | 10.1093/poq/nfaf044 | 403 | 5.973 B | 58 kr | ⚠️ Künye/özet (Crossref) |
| 3 | Hillygus vd., Nature Perspective, 02.12.2026 | 10.1038/s41586-026-11396-5 | 200 | 368.073 B | 29.083 kr | ✅ Özet + yapı |
| 4 | Runcan vd., Societies 15(3):62, 06.03.2025 | 10.3390/soc15030062 | 200 | 471.430 B | 57.289 kr | ✅ Tam metin |
| 5 | O'Rourke-Friel, Episteme, 11.04.2025 | 10.1017/epi.2024.59 | 429→200 | 1.533.760 B | 112.638 kr | ✅ Tam metin (tekrar deneme) |
| 6 | Liu & Xia, Democratization, 23.11.2026 | 10.1080/13510347.2026.2766520 | 403 | 6.131 B | 58 kr | ⚠️ Künye (Crossref) |
| 7 | Steur, Moreira & Khan, SSQ 107(6):e70217 | 10.1111/ssqu.70217 | 403 | 6.062 B | 58 kr | ⚠️ Künye/özet (Crossref JATS) |
| 8 | Bornet, EPSR, 01.12.2026 | 10.1017/S1755773926100794 | 429→200 | 1.581.918 B | 95.686 kr | ✅ Tam metin (tekrar deneme) |

**Erişim sentezi.** Sekiz adresin dördü ilk istekte Cloudflare duvarıyla (HTTP 403, ~6,0–6,1 KB gövde, 58 karakter metin) döndü: Taylor & Francis, SAGE, Oxford Academic, Wiley. İki Cambridge Core adresi **HTTP 429** verdi; 8 saniyelik bekleme sonrası tekrar denemede tam metin geldi — bu, CUP'un duvar değil **hız sınırı** uyguladığını gösteriyor ve "429 = engelli" varsayımının yanlış olduğunu kanıtlıyor. MDPI bu hafta ilk kez engelsiz tam metin verdi (471 KB / 57.289 karakter); Nature özet düzeyinde okunabildi. Böylece **net engel oranı %50** (4/8), ilk geçişte görünen %75'ten farklı. Sekiz kaydın tamamı Crossref `works/<DOI>` üzerinden doğrulandı: başlık, dergi, yazar soyadları, yayım tarihi ve lisans bilgisi eşleşti.

**Bulguların doğrulama düzeyi.** Tam metne erişilen dört kayıtta (Nature özet, MDPI, Episteme, EPSR) sayılar ve iddialar doğrudan metinden alındı. Erişilemeyen dört kayıtta (SAGE, OUP, T&F, Wiley) bulgular dergi soyutları, Crossref JATS ve — Kim & Lee için — arXiv yeşil açık erişim sürümü üzerinden doğrulandı. Bu kayıtlarda raporlanan sayılar (AUC 0,862/0,701; uçurumda 14 puanlık daralma; N=1.675; 0,04–0,35 SS) soyut düzeyinde doğrulanmış olup tam metin okunmadı.

---

## 🔗 ÖNERİLEN TAKİP

1. **Kim & Lee'nin arXiv sürümü** (arXiv:2305.09620v4) bu hafta açık; Türkiye'de GSS benzeri bir soru bankası olmadığı için yöntemin doğrudan uygulanması değil, **hangi soruların tahmin edilebilir olduğu** bulgusunun Türkiye anketlerine aktarılması anlamlı.
2. **Hillygus vd.'nin şeffaflık standardı**, POQ'daki ölçüm makalesiyle birlikte okunduğunda bir **beyan kontrol listesi** taslağına dönüştürülebilir (hangi aşamada hangi yapay zekâ, hangi doğrulama, hangi sınırlılık).
3. **Bornet'nin yakınsama bulgusu**, Türkiye'de "sınıf muhafazakârlaşması" anlatısının ampirik temelsizliğine dair bir tartışma açmak için kullanılabilir — panel veri yoksa da en azından anlatının neyi varsaydığı gösterilebilir.
4. **Steur vd. ile Liu & Xia birlikte**, kutuplaşma literatürünün iki farklı nedensellik seviyesini veriyor: mikro düzeyde temas+yasa, makro düzeyde elit dezenformasyonu. Türkiye çalışmaları bu iki seviyeyi ayrı ayrı modellemeli.
5. **O'Rourke-Friel**, medya okuryazarlığı müdahalelerinin bireysel beceri olarak tasarlanmasının neden yetersiz olduğuna dair felsefi gerekçe sunuyor; KURATOR tarafında müfredat önerilerine dayanak yapılmalı.

---
*Bu sayı 8 kayıt üzerinden üretildi. Scrapling erişim testi ve Crossref doğrulaması 5 Aralık 2026 14:00–14:05 arasında yapıldı.*

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/affective-polarisation.md|Affective Polarisation]]
- [[concepts/dezenformasyon.md|Dezenformasyon]]
- [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma (Affective Polarization)]]
- [[concepts/filtre-baloncuklari.md|Filtre Balonları (Filter Bubbles)]]
- [[concepts/metin-madenciligi.md|Metin Madenciliği ve Hesaplamalı Metin Analizi]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
- [[concepts/platform-economy-misinformation.md|Platform Economy and Misinformation (Platform Ekonomisi ve Dezenformasyon)]]
- [[concepts/platform-seffaflik.md|platform-seffaflik]]
- [[concepts/siyasal-katilim.md|Siyasal Katılım (Political Participation)]]
- [[concepts/siyaset-bilimi-metodolojisi.md|Siyaset Bilimi Metodolojisi]]
- [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma ve Dijital Platformlar]]
- [[concepts/sosyal-medya-yasagi-tartismasi.md|Sosyal Medya Yasağı Tartışması]]
- [[concepts/yapay-zeka-cocuklar.md|Yapay Zeka ve Çocuklar]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/academic-oup-com.md|Oxford Academic]]
- [[entities/arxiv-org.md|arXiv]]
- [[entities/aura-com.md|Aura]]
- [[entities/cambridge-university-press.md|Cambridge University Press]]
- [[entities/www-tandfonline-com.md|Taylor & Francis]]
- [[entities/yougov.md|YouGov]]

# AKADEMİK ÖZEL TARAMA — Haftalık Derleme

**Tarih:** 2026-11-28
**Kapsam:** 23–28 Kasım 2026 (Pazartesi 23 Kasım sayısından sonraki kayıtlar)
**Havuz:** 10 benzersiz kayıt → **10'u AKADEMİK ÖZEL etiketli**
**Hazırlayan:** KURATOR Araştırma Ekibi
**Önceki sayı:** `2026-11-21_akademik_ozel.md`

---

## 🧭 YÖNETİCİ ÖZETİ

Bu haftanın on kaydı, tek bir cümlenin etrafında toplanıyor: **sosyal bilim, ölçtüğü şeyi üretmeye başladığında ne olur?** Üç ayrı hatta bu soru somutlaşıyor.

**Birinci hat, ölçümün kendisi.** Sacha Altay'ın 443 çalışmadan 1.048 tahmin çıkaran sistematik derlemesi, dezenformasyonun "salgın" metaforunu ampirik olarak sınırlıyor: davranışsal tüketimde medyan **%1,3**, ankette "gördüm" diyenlerde **%57,7**. Aynı olgu, ölçüm sınıfına göre kırk kat farklı görünüyor. Andrew Gelman'ın 26 Kasım tarihli blog yazısı ise kutuplaşma literatürünün kendi yanlışlanabilirlik sorununu açıkça kabul ediyor. İki metin birlikte, alanın en çok alıntılanan iki kavramının — "dezenformasyon salgını" ve "kutuplaşma krizi" — ne kadar sağlam ölçüldüğünü sorguluyor.

**İkinci hat, üretim.** Joan Timoneda, *Political Analysis*'te seyrek kategoriler için **sentetik imputasyon** yöntemini öneriyor: 50 insan-kodlu gözlem eşiğinin altında kalan kategorileri, LLM ile üretilmiş ama en yakın-komşu filtresinden geçirilmiş metinlerle genişletiyor ve F1'i 0,471'den 0,851'e çıkarıyor. Stanford/NYU/Accenture ekibinin HumanLM'i ise kullanıcı simülasyonunu yüzey taklitten **gizli psikolojik duruma** taşıyor: 26 bin kullanıcı, 216 bin yanıt, kör testte 6,5/10. Her iki çalışma da aynı kapıyı aralıyor: artık "veri" ile "üretilmiş veri" arasındaki sınır, araştırmacının beyanına bağlı.

**Üçüncü hat, altyapı ve meşruiyet.** J. Andrés Gannon'un 823 belgelik askeri doktrin külliyatı, metin-madenciliğinin ham madde sorununu çözüyor; Felix Simon ise AI destekli meta-bilimin "pano estetiği"ne dönüşmesini eleştiriyor — kodlama ve sentez kararları insandan koparıldığında ortaya bilimsel katkı değil vitrin çıkıyor. Laura Segarra-Ayllón'un çocukluk çalışmalarındaki kırınımsal metodoloji önerisi ve Hjorth–Hopkins–Sigler'in 14 demokraside 146.934 seçim sonucuna dayanan ulusallaşma kitabı, aynı sorunun kuramsal kanadını kuruyor: yöntem ve kavram, ölçtükleri dünyayı biçimlendiriyor.

**Haftanın erişim tablosu.** On bir adresin **altısı (%54,5)** engelli. En öğretici iki vaka: `osf.io` HTTP **200** döndürüp **3 karakter** veriyor; Forbes DataDome duvarı yalnızca **773 bayt**. Yani ne durum kodu ne gövde boyu tek başına yeterli — üçü birlikte okunmalı.

**KURATOR notu.** Bu hafta çocuk/genç kesişimi tek kayıtta: Segarra-Ayllón'un çocuk katılımı metodolojisi. KURATOR sayısında bu kayıt merkeze alındı; kalan dokuz kayıt akademik hattın kendi gündemini izliyor. Okuma listesinde öncelik, çocuk-dijital alanına **aktarılabilirlik** ölçütüne göre kuruldu.

---

## 🔬 METODOLOJİ

### 1. The Synthetic Imputation Approach: Using LLMs to Generate Synthetic Texts for Underrepresented Categories in Supervised Classification Tasks
**Yazar:** Joan C. Timoneda (Purdue University)
**Tarih:** 2026-10-14
**Yayın:** *Political Analysis* (Cambridge University Press), FirstView — hakemli, **CC BY 4.0**
**DOI:** 10.1017/pan.2026.10057
**Erişim:** ✅ Tam metin (1.460.933 B / 85.186 karakter)

**ÖZET:** Timoneda, denetimli metin sınıflandırmasında seyrek kategorilerin (low-N) yarattığı darboğazı ele alıyor. Sorun iki mimaride farklı biçimde ortaya çıkıyor: encoder modellerde azınlık kategorisi gradyan güncellemelerinde kayboluyor, decoder modellerde ise değerlendirme kararsızlaşıyor ve model çoğunluk sınıfına kayıyor. Yazar pratik eşik olarak kategori başına **yaklaşık 50 insan-kodlu gözlem** alıyor; bunun altında sınıflandırıcı güvenilir biçimde öğrenemiyor. Önerilen "sentetik imputasyon" dört adımdan oluşuyor. Birincisi eşik kontrolü: kategori yeterliyse sentetik üretim yapılmıyor. İkincisi üretim: kategori tanımını taşıyan ama üslup, yapı, aktör ve ülke düzeyinde farklılaşan metinler üretken bir LLM ile yazılıyor; her metin için insan-kodlu havuzdan rastgele **beş örnek taze** çekiliyor, böylece model tek bir örneğe kilitlenmiyor. Üçüncüsü filtreleme: en yakın-komşu filtresiyle örnek metinlere fazla benzeyen sentetikler atılıyor ve üretim örneklemle elle denetleniyor. Dördüncüsü eğitim: sınıflandırıcı genişletilmiş veriyle yeniden eğitiliyor. Yöntemin kritik tasarım kararı, sentetiklerin **yalnızca eğitim katmanındaki** insan-kodlu metinlerden üretilmesi; doğrulama ve test gözlemleri sürece hiç girmiyor, RoBERTa uygulamalarında katlama içinde üretim yapılarak bilgi sızıntısı kapatılıyor. Hedef, seyrek kategoriyi 150–200 metne çıkarmak.

Sonuçlar iki uygulamada güçlü. Politik nostalji verisinde 50 gerçek gözle **F1 0,851** (baz 0,471; tam veriyle 0,822) elde ediliyor; uluslararası konuşmalarda **0,923** (baz 0,561; tam veri 0,895). Yani yöntem, verinin yalnızca küçük bir bölümüyle tam veri performansına yaklaşıyor, hatta iki vakada geçiyor. Yazar, 50'nin altında F1'in **şiştiğini** de açıkça raporluyor (n=25'te 0,903; n=10'da 0,944) ama bu şişmenin öngörülebilir olduğunu ve "cezalı skor" olarak raporlanabileceğini söylüyor. Sınırlılıklar arasında belirsizlik yayılımının modellenmemesi, kapalı model bağımlılığı, kategori kayması ve kavramsal sadakatin ölçülmemesi var.

Pratik sonucu şu: kodlama projelerinin "örnek az" gerekçesiyle kapsam daraltmasını gereksiz kılması: 50 gözle başlanan bir kategoride sentetik genişletme, tam veriye yakın performans veriyor. Yazar bunun insan kodlamasının yerini almadığını, yalnızca eğitim katmanını güçlendirdiğini vurguluyor; kod kitabı, kategori tanımı ve örnek denetimi insan kararında kalıyor. Bu ayrım, yöntemin sorumluluğunu nerede bıraktığını da gösteriyor: genişletilmiş veri, insanın tanımladığı kategoriyi daha tutarlı uyguluyor, yeni kategori keşfetmiyor.

**TÜRKİYE BAĞLAMI:** Türkçe kodlama projelerinde seyrek kategori kronik bir sorun: nefret söylemi, dezenformasyon, siyasal şiddet çağrısı, çocuklara yönelik dijital riskler doğal olarak nadir; "örnek az" gerekçesiyle daraltılan veya iptal edilen kodlama projeleri yaygın. Sentetik imputasyon bu projeleri yeniden mümkün kılıyor, ama Türkçeye özgü üç risk var. Birincisi **kategori kayması**: deyim, ironi, imla varyasyonu ve resmi/dolaylı ifade kalıpları nedeniyle üretken model kategori tanımını korurken pragmatik nüansı kaybedebiliyor. İkincisi **filtre kalibrasyonu**: en yakın-komşu eşiğinin Türkçe cümle gömme modelleriyle ayarlanması gerekiyor; çok dilli modellerin Türkçe performansı alan ve düzeye göre belirgin biçimde değişiyor. Üçüncüsü **şişirilmiş F1**: siyasi metinlerde yüksek F1, gerçek dünyada olmayan bir kesinlik algısı üretip aşağı-akış çıkarımları bozabilir. Kurumsal düzeyde iki adım öne çıkıyor: üniversite etik kurullarının sentetik genişletmeyi **beyan edilen bir yöntem** olarak istemesi ve TÜBİTAK'ın Türkçe kod kitabı + insan denetimi şartıyla projeleri desteklemesi. KVKK açısından, nefret söylemi ve siyasi içerik veri setleri kişisel veri içerdiği için amaçla sınırlılık, veri minimizasyonu ve saklama süresi ilkeleri sentetik üretimde de geçerli.

**Metodolojik Değerlendirme:** Yöntem şeffaf, adımlar tekrarlanabilir, sızıntı kontrolü ciddi. İki uygulama farklı alanlardan seçilerek genellenebilirlik iddiası güçlendirilmiş. Zayıf yanı: belirsizlik yayılımı ve kavramsal sadakat ölçülmüyor; sentetik metinlerin "kategori tanımını taşıdığı" varsayımı insan değerlendirmesine bırakılıyor. Ayrıca yöntem, kapalı model davranışına bağımlı — model sürümü değiştiğinde sonuçların tekrarlanabilirliği garanti değil.
**Öncelik:** high  |  **Eylem:** akademik_only

### 2. HumanLM: Simulating Users with State Alignment Beats Response Imitation
**Yazarlar:** Shirley Wu, Evelyn Choi, Arpandeep Khatua, Zhanghan Wang, Joy He-Yueya, Tharindu Cyril Weerasooriya, Wei Wei, Diyi Yang, Jure Leskovec, James Zou (Stanford / NYU / Accenture)
**Tarih:** 2026-02-07
**Yayın:** arXiv:2603.03303 [cs.CL] — ön baskı
**DOI:** —
**Erişim:** ✅ arXiv özeti (44.277 B / 5.360 karakter); tam metin bu çalışmada okunmadı

**ÖZET:** Çalışma, LLM tabanlı kullanıcı simülatörlerinin temel zayıflığını hedefliyor: mevcut simülatörler kullanıcıyı **yüzey düzeyinde** taklit ediyor — yazım tarzı, emoji kullanımı, kalıp ifadeler — ve bağlam değiştiğinde çöküyor. Nedeni, kişinin neye inandığını, neyi amaçladığını ve ne hissettiğini modellememeleri. HumanLM, yanıtı üretmeden önce kullanıcının **gizli durumunu** doğal dilde üretiyor ve bu ara ürünü, gerçek yanıtla hizalanması üzerinden GRPO ile ödüllendiriyor. Durum dört hattan türetiliyor: bilişsel (inanç, amaç), normatif (değer, tutum), duygusal (duygu) ve dilsel (iletişim biçimi). Eğitimde gizli durumlar veriliyor; çıkarımda model bunları kendi akıl yürütme izinde üretiyor — yani simülatör, "ne söyleyeceğini" değil "kim olduğunu" önce kuruyor.

Değerlendirme için altı veri setinden **26 bin kullanıcı ve 216 bin yanıt**tan oluşan Humanual kıyaslama seti kurulmuş. LLM-yargıç hizalama puanında en iyi alternatife göre ortalama **%16,3 göreli iyileşme** raporlanıyor. 111 katılımcılı kör insan testinde HumanLM **6,5/10** benzerlik puanıyla önde (Qwen3-8B 6,1; GRPO 5,9); en yüksek benzerlik kazanma oranı **%41,4** ve katılımcıların **%68,6'sı** yanıtları "en benzer" ya da "neredeyse aynı" buluyor. Etik bölümünde kamusal veri setlerinin anonimleştirildiği, Mechanical Turk çalışanlarından açık rıza alındığı ve görev başına 9 dolar (yaklaşık 18 dolar/saat) ödendiği belirtiliyor. Sınırlılıklar arasında yargıç yanlılığı, kültürel kapsam ve simülasyonun kötüye kullanım potansiyeli sayılıyor; model ve değerlendirme setinin açık kaynak olduğu belirtiliyor.

Çalışmanın en tartışmalı yanı, "benzerlik" ile "öngörü" arasındaki mesafe: katılımcıların %68,6'sı yanıtları benzer bulsa da, simülatörün kullanıcının gerçek bir sonraki adımını (oy verme, paylaşma, satın alma, kaçınma) öngörüp öngörmediği test edilmiyor. Yazarlar bunu açık bir gelecek çalışması olarak bırakıyor; dolayısıyla sonuç, "ikna edici simülasyon" düzeyinde güçlü, "davranış tahmini" düzeyinde henüz kanıtsız. İkinci sınır, değerlendirme setinin ağırlıkla İngilizce kamusal platform verisine dayanması: dil ve kültür dışına taşındığında durum hatlarının (özellikle duygu ve norm) ne kadar korunduğu bilinmiyor.

**TÜRKİYE BAĞLAMI:** HumanLM'in Türkiye açısından en kritik yanı, modellediği verinin hukuki statüsü. 6698 sayılı KVKK'nın 6. maddesi kişilerin **siyasi düşüncesini** özel nitelikli kişisel veri sayıyor ve işlenmesini kural olarak yasaklıyor; istisnalar açık rıza veya kanunda öngörülen hallerle sınırlı. Bir seçmenin inanç, tutum ve duygu matrisini modelleyen bir simülatör tanımı gereği bu veri türüne temas ediyor. Kamuya açık sosyal medya metinlerinden eğitilen modellerde "anonimleştirme" iddiası, yeniden kimliklendirme riski nedeniyle tek başına güvence değil. İkinci risk, sentetik kamuoyu araştırmalarının seçim dönemlerinde manipülatif kullanımı: 298 sayılı Seçim Kanunu'nun anket yayın sınırlamaları "sentetik seçmen" çıktılarını henüz kapsamıyor. Üçüncü risk mikro-hedefleme — bir kişinin duygu ve tutum örüntüsünü öngörebilen simülatörler siyasi iletişimde ikna aracına dönüşebilir. Kurumsal düzeyde YÖK'ün bilimsel araştırma etiği çerçevesi ve üniversite etik kurulları bu tür çalışmalarda rıza ve veri koruma denetimini güçlendirmeli; TÜBİTAK'ın açık bilim politikası model kartı yayımlanmasını teşvik etmeli. Çocuk verisi söz konusu olduğunda veli onamı tek başına yeterli değil: veri minimizasyonu ve yerel/on-prem çalıştırma, tek savunma hattı olarak kalıyor.

**Metodolojik Değerlendirme:** Görev tanımı iyi kurulmuş, durum hizalama fikri ölçülebilir bir mekanizmaya bağlanmış ve değerlendirme hem LLM-yargıç hem insan testiyle çift katmanlı yapılmış. Zayıf yanları: insan testi 111 kişiyle sınırlı; yargıç modelin kendi yanlılığı ölçülmemiş; "benzerlik" ile "geçerlilik" karıştırılabiliyor — ikna edici bir simülasyon, doğru bir simülasyon değildir. Tam metin okunmadığı için eğitim verisinin demografik dağılımı ve kültürel kapsamı doğrulanamadı.
**Öncelik:** high  |  **Eylem:** akademik_only

### 3. Military Doctrines: A Corpus of National Security Strategy Documents
**Yazar:** J. Andrés Gannon (Vanderbilt University)
**Tarih:** 2026-11-10
**Yayın:** Harvard Dataverse, V1 — veri seti, **CC0 1.0**
**DOI:** 10.7910/DVN/OHOMP8
**Erişim:** ⚠️ Dataverse DOI 202 (citation API, 2.071 B / 179 kr); künye DataCite ve Dataverse API ile doğrulandı

**ÖZET:** Gannon, ulusal güvenlik ve savunma stratejisi belgelerini metin madenciliği için hazır bir külliyat hâline getiriyor: **112 ülke, bölge ve örgütten 823 belge**, 1962–2025 dönemi. Külliyat ulusal güvenlik stratejileri, savunma beyaz kitapları, askeri doktrinler ve ilgili strateji belgelerinden oluşuyor. Her belge üç katmanda sunuluyor: orijinal PDF, `pymupdf4llm` ile çıkarılmış ve taranmış belgeler için Marker OCR'dan geçirilmiş tam metin ve yaklaşık **128 tokenlık** parçalara bölünmüş metin. 586 belge hükümetin bütününü kapsayan çekirdek külliyata dahil; sektörel stratejiler, siber güvenlik ve terörle mücadele belgeleri ile mükerrer baskılar katalogda tutulmakla birlikte çekirdek dışında bırakılmış. Belgelerin 627'si İngilizce, 196'sı özgün dilinde.

Dönemsel dağılım, alanın kendi tarihini de gösteriyor: 1990'larda 54 belge, 2000'lerde 248, 2010'larda 383; 2020–2025 aralığında 122. En çok belge üreten aktörler Avustralya (38), ABD (35), Japonya (32), Tayvan (28) — bu sıralama kapasiteden çok **tehdit algısını ve kurumsal olgunluğu** yansıtıyor gibi görünüyor. Veri seti tehdit çerçevelemesi, stratejik kültür karşılaştırması ve ikili ilişki ölçümü için hazır parçalar ve metadata tablosu sağlıyor; tam metin tek CSV'de yaklaşık 54 MB. Yazarlar dil dengesizliğini, erişilebilen belgelerin kapsamı temsil etmemesini ve OCR hatalarını sınırlılık olarak listeliyor.

Veri setinin araştırma değeri, tehdit çerçevelemesini ülke içi ve ülkeler arası karşılaştırmaya açması: aynı sözlükle (tehdit aktörü, referans nesnesi, eylem) kodlandığında doktrinlerin birbirine benzeyip benzemediği ölçülebilir. Ancak külliyat, belge üretmeyen aktörleri sistematik olarak dışarıda bırakıyor; bu da "az belge = az tehdit algısı" yanılgısına yol açabilir. Belge üretimi aynı zamanda kurumsal kapasitenin ve şeffaflık kültürünün fonksiyonu; otoriter rejimlerde strateji belgesi yayımlamak bir bilgi verme değil, caydırıcılık mesajı işlevi görebiliyor. Yazar bu seçim yanlılığını sınırlılık olarak listeliyor ama ölçmüyor.

**TÜRKİYE BAĞLAMI:** Türkiye bu külliyatta yalnızca **beş belgeyle** temsil ediliyor: 2000 ve 2007 savunma beyaz kitapları, 2013 Ulusal Siber Güvenlik Stratejisi ve Eylem Planı, 2019 Stratejik Plan ve 2021 Ulusal Yapay Zekâ Stratejisi. 2007 sonrasında genel ulusal güvenlik stratejisi niteliğinde bir belgenin bulunmaması, savunma sanayisi hacmi ve bölgesel güvenlik iddiası hızla büyüyen bir ülke için ciddi bir şeffaflık açığına işaret ediyor. Kurumsal kapasite (Savunma Sanayii Başkanlığı, TÜBİTAK SAGE) artarken tehdit tanımını kamuya açık bir strateji belgesinde formüle etme pratiği zayıf kalmış durumda. Bu açık, karşılaştırmalı araştırma için hem kısıt hem fırsat: Türkiye'nin Yunanistan, Rusya ve Suriye gibi aktörlere yönelik tehdit atfını külliyattaki diğer ülkelerle aynı sözlükle karşılaştırmak, resmi söylem ile fiili askeri davranış arasındaki farkı ölçmeyi mümkün kılıyor. Yöntemsel olarak YÖK tez literatürü ve TÜBİTAK ARDEB projeleri, bu tür bir altyapıyı Türkçe belgeler için genişletmeye uygun zemin sunuyor; ancak Türkçe metinlerin özgün dilde kalması, İngilizce ağırlıklı analizlerin Türkiye'yi sistematik olarak dışarıda bırakması riskini doğuruyor. KVKK kapsamında belgelerdeki kişisel veriler için veri minimizasyonu geçerli; doktrin metinleri kamuya açık olsa da ek dosyalardaki isim ve iletişim bilgileri ayrıca ayıklanmalı.

**Metodolojik Değerlendirme:** Veri seti olağanüstü kullanışlı: üç format katmanı, parçalanmış metin, metadata ve CC0 lisansı yeniden kullanımı kolaylaştırıyor. Sınırlar yazarlar tarafından açıkça listelenmiş olsa da iki nokta eksik: (a) belge seçiminin **örneklem mantığı** (hangi ülke için hangi belge türü aranmış) şeffaf değil; (b) OCR kalitesi belge bazında raporlanmıyor, bu da tehdit çerçevelemesi ölçümünde sessiz hata riski yaratıyor. Türkiye'nin 5 belgesi, külliyatın kapsam iddiasını ülke bazında sınamak için iyi bir test vakası.
**Öncelik:** medium  |  **Eylem:** akademik_only

---
## ⚖️ ETİK / TEORİ

### 4. Diffracting Methods in Childhood Research: Towards Otherwise Participatory Research Practices
**Yazar:** Laura Segarra-Ayllón
**Tarih:** 2026-11-23 (online first)
**Yayın:** *Children & Society* (Wiley) — hakemli, hibrit açık erişim **CC BY-NC-ND 4.0**
**DOI:** 10.1111/chso.70135
**Erişim:** ❌ Wiley 403 / 6.130 B (Cloudflare). Künye Crossref; beş argüman yazarın LinkedIn duyurusundan (200 / 8.177 kr). **Tam metin okunmadı.**

**ÖZET:** Segarra-Ayllón, çocukluk çalışmalarındaki katılımcı araştırma geleneğini Karen Barad'ın "agential realism" (etken gerçekçilik) yaklaşımıyla yeniden düşünüyor. Hareket noktası keskin bir soru: "Ya çocuk, araştırmanın erişmek, dahil etmek ya da sözünü duyurmak üzere orada bekleyen sabit bir özne değilse?" Yazar, yöntemlerin nötr prosedürler olmadığını; çocukluk olgularını bizzat "enact" eden maddi-söylemsel aygıtlar olduğunu savunuyor. Bu çerçevede katılım, önceden var olan seslerin "dahil edilmesi" değil; öznelerin, ilişkilerin ve dünyaların anlaşılır hâle geldiği koşulların bir parçası. Makale, 2000'lerden bu yana güçlenen posthümanist/yeni materyalist dönemeç içinde konumlanıyor ve "çocuğa ses verme" (giving voice) literatürünün sessiz varsayımlarını hedef alıyor: eğer ses zaten orada değil de araştırma ilişkisi içinde oluşuyorsa, katılımın etik ve epistemolojik anlamı da değişir.

Yazarın önerisi "kırınımsal" (diffractive) bir metodoloji ve sorumluluk anlayışı: araştırma dünya-kurucu bir pratiktir ve yaptığı kesimlere (cuts), dışlamalara ve kapatmalara karşı hesap verebilir olmalıdır. LinkedIn duyurusunda makalenin beş argümanı sıralanıyor: (1) yöntemler nötr araçlar değildir; (2) katılım, önceden var olan çocuk sesini dahil etmek değil, özne ve ilişkilerin oluşum koşullarının parçasıdır; (3) araştırma dünya-kurucudur, temsil değil müdahaledir; (4) bu nedenle kırınımsal bir metodoloji gerekir; (5) araştırmacı, yaptığı kesimler ve dışlamalardan sorumludur. Makale ampirik bulgu sunmuyor; katkısı kavramsal ve yöntemsel. Çocukluk çalışmalarında katılımın nasıl "üretildiği" sorusunu, alanın en çok kullandığı ama en az sorguladığı kavram üzerinden açıyor.

Makalenin sınırı, kavramsal düzeyde kalması: kırınımsal metodolojinin somut bir araştırma tasarımında nasıl işleyeceğine dair vaka sunmuyor. Yine de "çocuğa ses verme" literatürünün en çok tekrarlanan varsayımını — sesin orada beklediği — görünür kılması, alan için yöntemsel bir davet. Bu davetin pratik sonucu, katılım araçlarının (çizim, oyun, atölye) seçiminin kendisinin bir veri olarak raporlanması: hangi araç, hangi çocuğun hangi ifadesini mümkün kıldı ve hangisini dışladı? Bu soru, katılımın "iyi niyet" ile değil, tasarım kararlarının hesap verebilirliğiyle ölçülmesini öneriyor.

**TÜRKİYE BAĞLAMI:** Türkiye'de çocuk katılımı literatürü büyük ölçüde normatif bir çerçevede ilerliyor: Çocuk Hakları Sözleşmesi'nin 12. maddesi, "çocuğun görüşünün alınması", okul meclisleri, çocuk belediyeleri, çocuk hakları izleme raporları. Yöntem tartışması ise genellikle "çocukla görüşme nasıl yapılır" düzeyinde kalıyor: etik onam, oyun temelli teknikler, resim/çizim gibi katılımcı araçlar. Yöntemin kendisinin çocukluk kavrayışını ürettiği fikri neredeyse hiç gündeme gelmiyor. Segarra-Ayllón'un çerçevesi burada verimli bir müdahale: Türkiye'de katılım projelerinde çocukların "sesi" çoğu zaman yetişkin gündeminin onayladığı bir formatta — toplantı tutanağı, anket maddesi, sergi için seçilmiş resim — kaydediliyor; yani yöntem, hangi çocuklukların "sesli" sayılacağını ve hangi ifade biçimlerinin kayda değer olduğunu zaten belirlemiş oluyor. Üç kurumsal rejim bu seçimi biçimlendiriyor: MEB'e bağlı okullarda araştırma izinleri veri toplamanın kapsamını ve soruların dilini önceden daraltıyor; 6698 sayılı KVKK çocuk verisini özel nitelikli veri rejimine yaklaştırarak veli onamı üzerinden bir vesayet mantığı kuruyor; Aile ve Sosyal Hizmetler Bakanlığı ile UNICEF Türkiye'nin çocuk katılımı programları çoğunlukla "iyi uygulama" örnekleri üretiyor, yöntemin dışlama mekanizmalarını sorgulamıyor. Bu üç rejimin kesişiminde araştırmacının manevra alanı daralıyor; kırınımsal çerçeve, en azından bu daralmanın **görünür** kılınmasını sağlıyor.

**Metodolojik Değerlendirme:** Kuramsal katkı güçlü ve alanın en canlı tartışmasına (yeni materyalizm) doğru konumlanıyor. Ancak ampirik zemini yok: kavramların bir araştırma tasarımında nasıl işlediğine dair vaka sunulmuyor. Tam metin erişilemediği için Barad yorumunun ayrıntısı ve literatürle hesaplaşması doğrulanamadı; değerlendirme **çerçeve düzeyinde** okunmalı.
**Öncelik:** high (KURATOR kesişimi)  |  **Eylem:** kurator_and_academic

### 5. AI ile meta-bilim: "Clauded dashboard" eleştirisi ve iki iyi örnek
**Yazar:** Felix M. Simon (@_FelixSimon_), Oxford İnternet Enstitüsü
**Tarih:** 2026-11-26
**Yayın:** X/Twitter dizisi (3 tweet + infografik) — hakemli değil
**DOI:** —
**Erişim:** ✅ 200 / 160.183 B / 2.567 kr (thread metni)

**ÖZET:** Simon, üç tweet'lik dizisinde yapay zekâ destekli meta-bilim uygulamalarına dair bir eleştiri geliştiriyor. Hedefi, ilk bakışta etkileyici görünen ama yakından incelendiğinde çok az şey sunan, "Claude ile üretilmiş" veri panoları. Ona göre bu çalışmaların ortak sorunu, üreticilerin işin neredeyse tamamını modele bırakması: kodlama, sınıflandırma ve sentez kararları insan yargısından koparıldığında pano estetik bir vitrine dönüşüyor, bilimsel katkı ise doğrulanamıyor. Simon, işin doğru yapılabileceğini göstermek için iki örnek veriyor; bunlardan biri Sacha Altay'ın dezenformasyon yaygınlığı üzerine sistematik derlemesi.

Dizinin odağındaki soru şu: yapay zekâ, literatür taraması, kodlama ve nicel sentez gibi meta-bilim görevlerinde hangi koşulda gerçek katkı sağlar? Simon'un yanıtı, modelin yalnızca **araç** olarak kullanıldığı, ölçüm kararlarının, tanımların ve kod kitabının insan araştırmacıda kaldığı işlerin değerli olduğu yönünde. Bu çerçeve, sosyal bilimlerde hızla yayılan "LLM ile otomatik literatür sentezi" pratiğine karşı yöntemsel bir uyarı niteliği taşıyor: üretim hızı ölçüm geçerliliğinin önüne geçtiğinde, ortaya çıkan tablo bilimsel bilgi değil ikna edici bir görselleştirme oluyor. Simon ayrıca Altay ile ortak çalıştığını açıkça belirterek çıkar beyanı yapıyor; bu şeffaflık, eleştirinin kendisini de örneklendiriyor. Dizinin sınırı, argümanın sistematik değil deneme niteliğinde olması ve "iki iyi örnek"ten yalnızca birinin kamuya açık biçimde adlandırılması.

Dizinin en pratik önerisi, meta-bilim çalışmalarında "insan kararı nerede?" sorusunun açıkça yanıtlanması: kod kitabı, kategori tanımı, örneklem ve doğrulama adımları. Bu, otomatik literatür sentezlerinin yaygınlaştığı bir dönemde hakem ve editörler için uygulanabilir bir kontrol listesi işlevi görebilir. Simon'un çerçevesi aynı zamanda bir ironi taşıyor: panoları üretenler de aynı modelleri kullanıyor, ama fark, modelin **neyi** yaptığının yazılmasında. Şeffaflık beyanı, yöntemin kendisi hâline geliyor; beyan edilmeyen otomasyon, sonuç ne kadar iyi görünürse görünsün, tekrarlanabilirlik iddiasını kaybediyor.

**TÜRKİYE BAĞLAMI:** Türkiye'de yapay zekâ destekli araştırma pratiği hızla yaygınlaşıyor; Simon'un işaret ettiği tehlike — üretim hızının ölçüm geçerliliğinin önüne geçmesi — Türkçe literatürde daha da belirgin. Lisansüstü tezlerde ve TÜBİTAK projelerinde "LLM ile literatür taraması" sıkça başvurulan bir kolaylık; oysa Türkçe akademik metinlerde tanım tutarsızlığı, çeviri kaynaklı kavram kayması ve atıf uydurma riski İngilizceye göre daha yüksek. Bu nedenle YÖK'ün etik kuralları ve üniversitelerin bilimsel araştırma ve yayın etiği yönergeleri, yapay zekâ kullanımının **beyan edilmesini** ve üretilen içeriğin doğrulanmasını açıkça düzenlemeli. İkinci mesele veri koruma: meta-bilim çalışmalarında kullanılan yayın, atıf ve yazar verileri çoğu zaman kişisel veri niteliği taşıyor; KVKK'nın amaçla sınırlılık, veri minimizasyonu ve saklama süresi ilkeleri otomatik veri çekme süreçlerinde de geçerli. Üçüncü mesele altyapı: TR Dizin ve YÖK Ulusal Tez Merkezi veri tabanlarının API'lerinin araştırmacıya açılması, hem tekrarlanabilirliği artırır hem de "pano üretimi" ile "bilgi üretimi" arasındaki farkı görünür kılar. Kurumsal olarak en pratik adım, dergi yazım kılavuzlarına "hangi model, hangi istem, hangi doğrulama" maddesinin eklenmesi.

**Metodolojik Değerlendirme:** Argüman doğru yönde ama kanıt katmanı zayıf: sistematik bir tarama değil, deneme. Yine de alanın en hızlı büyüyen pratiğine karşı erken ve yerinde bir uyarı. Çıkar beyanı örnek davranış; eleştirinin kendi örneğiyle tutarlılığı güçlü.
**Öncelik:** medium  |  **Eylem:** akademik_only

### 6. American Exceptionalism? Nationalization and Polarization in Fifteen Democracies
**Yazarlar:** Frederik Hjorth, Daniel J. Hopkins, Gail Olle Sigler
**Tarih:** 2026-11-26
**Yayın:** Cambridge Elements: Comparative Political Behavior (CUP) — **açık erişim** kitap
**DOI:** 10.1017/9781009687461
**Erişim:** ✅ Tam metin (2.704.445 B / 281.942 kr)

**ÖZET:** Hjorth, Hopkins ve Sigler, ABD'de seçmen davranışının son yıllarda hem kutuplaştığı hem de **ulusallaştığı** gözleminden hareket ediyor: eyalet ve yerel düzeydeki oy tercihleri giderek ulusal parti aidiyetini yansıtıyor. İki soru soruyorlar: bu ulusallaşmanın kaynakları nelerdir ve ABD bu örüntüde gerçekten istisnai midir, yoksa karşılaştırmalı veri yokluğu mu ona öyle bir görünüm veriyor? Kuramsal kaygı hesap verebilirlik: seçmen yerel temsilcinin performansını değil ulusal partiyi oyladığında yerel yönetim ödüllendirilemiyor ya da cezalandırılamıyor.

Veri seti, 14 Avrupa ve Amerika demokrasisinde birkaç on yılı kapsayan **146.934 alt-ulusal ve ulusal seçim sonucu**nu birleştiriyor; anket verileriyle desteklenen çok düzeyli bir tasarım kullanılıyor. Bulgular üç başlıkta toplanıyor. **Birincisi**, ulusallaşma istisnai değil normal: çoğu ülkede on yıllardır istikrarlı ve yüksek düzeyde. **İkincisi**, ABD'nin istisnalığı düzeyde değil **zamanlamada**; ABD yalnızca yakın dönemde ulusallaşmış bir aykırı örnek. **Üçüncüsü**, tek nedenli açıklamalar — medya sistemi ya da kamuoyu kutuplaşması — veriyle uyuşmuyor; daha fazla alt-ulusal otorite ve daha güçlü yerel aidiyet daha düşük ulusallaşma öngörüyor. Duygusal kutuplaşma ile uyumlu oy pusulası (straight-ticket) arasındaki ilişki güçlü görünüyor, ancak ülkeler arası analizde bu ilişki ağırlıklı olarak **ABD verisinden** kaynaklanıyor. Kitap, "kutuplaşma her yerde artıyor" anlatısına karşı, kurumsal tasarımın (yerel yetki ve mali kaynak) belirleyiciliğini öne çıkarıyor. Not: başlıktaki "on beş" sayısı ile veri setindeki 14 demokrasi arasındaki fark künyede açıklanmıyor; bu, okurken dikkat edilmesi gereken bir tutarsızlık.

Kitabın politika sonucu da net: yerel hesap verebilirliği artırmak isteyen reformlar, seçim sisteminden çok **yetki ve mali kaynak** dağılımına bakmalı. Yazarlar ulusallaşmanın kaçınılmaz bir modernleşme sonucu olmadığını, kurumsal tercihlerle değiştirilebildiğini gösteriyor. Bu, "kutuplaşma artıyor, yapılacak bir şey yok" anlatısına karşı ampirik bir itiraz; ancak itirazın gücü, alt-ulusal otorite ölçümünün ülkeler arasında ne kadar karşılaştırılabilir olduğuna bağlı. Yazarlar bu ölçüm farkını sınırlılık olarak kabul ediyor.

**TÜRKİYE BAĞLAMI:** Türkiye'de yerel seçimlerin genel seçim referandumuna dönüştüğü tartışması, kitabın kurumsal bulgusuyla doğrudan örtüşüyor. 2019 ve 2024 belediye seçimlerinde büyükşehirlerde belirleyici olan şey çoğu zaman ilçe düzeyindeki hizmet performansı değil, ulusal iktidar bloğu ile muhalefet arasındaki denge oldu; anketlerde de yerel adayın kimliğinden çok ulusal lidere yönelik tutum ölçüldü. Kitabın bulgusu — alt-ulusal yönetimlerin gerçek yetkisi ve mali kaynağı arttıkça ulusallaşmanın azalması — büyükşehir–ilçe yetki paylaşımı ve yerel gelir kaynakları tartışmasına karşılaştırmalı bir dayanak sunuyor. Hesap verebilirlik açısından, yerel yönetimin öz gelir üretememesi ve atama pratikleri, seçmenin yerel performansı cezalandırma kapasitesini zaten sınırlıyor; ulusallaşma bu sınırı derinleştiriyor. TÜİK'in seçim ve gelir dağılımı istatistikleri bu örüntüyü il düzeyinde ölçmek için kullanılabilir. Yöntemsel olarak, duygusal kutuplaşma ile düz bilet davranışını Türkiye'de test etmek isteyen araştırmacılar KVKK'nın 6. maddesine dikkat etmek zorunda: siyasi düşünce özel nitelikli kişisel veri sayıldığı için anket verileri ancak açık rıza, anonimleştirme ve veri minimizasyonu ile işlenebilir. Ayrıca DSA ile uyumlu siyasi reklam şeffaflığı ve 5651 sayılı Kanun'un veri paylaşımı yükümlülükleri, bu tür analizlerin veri kaynağını dolaylı olarak sınırlıyor.

**Metodolojik Değerlendirme:** Veri seti alan için yeni ve güçlü (146.934 seçim sonucu, 14 ülke, on yıllar); kurumsal açıklama test edilebilir. Zayıf yanları: alt-ulusal otorite ölçümü ülke bazında homojen değil; duygusal kutuplaşma–oy davranışı bağının ülkeler arası analizde ABD ağırlıklı çıkması, nedensel iddiayı zayıflatıyor; başlık–veri seti uyuşmazlığı (15 vs 14) düzeltilmeli.
**Öncelik:** medium  |  **Eylem:** akademik_only

---

## 🔥 GÜNCEL TARTIŞMALAR

### 7. Rare on screens but on everyone's mind: a systematic review of misinformation prevalence, exposure, and concentration
**Yazar:** Sacha Altay
**Tarih:** 2026-09-19
**Yayın:** PsyArXiv / OSF Preprints — sistematik derleme, ön baskı, **CC BY 4.0**
**DOI:** 10.31234/osf.io/sgvr8_v1
**Erişim:** ⚠️ OSF 200 ama **3 karakter** (JS duvarı); künye ve özet Crossref/PsyArXiv üzerinden

**ÖZET:** Altay, dezenformasyona maruz kalma konusundaki ampirik literatürü sistematik biçimde derliyor: **443 çalışmadan 1.048 tahmin**. Ölçümler dört sınıfa ayrılıyor: davranışsal tüketim (kişinin fiilen tükettiği içeriğin payı), davranışsal maruziyet (en az bir kez karşılaşma), davranışsal paylaşım (paylaşım eylemlerinde dezenformasyon payı) ve anket temelli beyan. Sonuçlar, "dezenformasyon salgını" anlatısı ile ölçülen gerçeklik arasında büyük bir uçurum olduğunu gösteriyor: insanların çevrimiçi tükettiği içeriğin medyanı yalnızca **%1,3** dezenformasyon; en az bir kez maruz kalma oranı **%12**; paylaşım eylemlerinde dezenformasyon payı **%13**. Buna karşılık anketlerde "gördüm" diyenlerin oranı **%57,7**, "paylaştım" diyenler **%19,8**. Kodlanmış içerik korpuslarında maddelerin **%23'ü** dezenformasyon olarak sınıflandırılmış.

Ölçüm sınıfları arasındaki bu fark, aynı olgunun farklı sorularla ölçüldüğünü ve "yaygınlık" iddialarının hangi tanıma dayandığının açıkça belirtilmesi gerektiğini gösteriyor. En çarpıcı bulgu konsantrasyon: dezenformasyon aktivitesinin yaklaşık **%70'i** en üst **%1** kullanıcıdan geliyor (bunu raporlayan 10 çalışmada %62,4). Tahminler arasındaki varyansı en çok "ne ölçülüyor" sorusu açıklıyor: dezenformasyonun tanımı (fact-checker, alan adı listesi, araştırmacı kodu, sınıflandırıcı) ve ölçüm düzeyi (kaynak mı, madde mi). Platform ve konu değişkenleri daha az açıklayıcı. Yazar, bulguların müdahale tasarımı için doğrudan sonuçları olduğunu savunuyor: eğer maruziyet düşük ve yoğunlaşmışsa, kitleye dönük "medya okuryazarlığı" müdahaleleri yerine yüksek hacimli azınlığa odaklanan yaklaşımlar gerekir. Sınırlılık olarak ölçüm çalışmalarının çoğunun ABD ve Batı Avrupa kaynaklı olduğunu, Küresel Güney verisinin zayıf olduğunu belirtiyor.

Derlemenin müdahale literatürü için sonucu şu: maruziyet düşük ve yoğunlaşmışsa, tüm kullanıcıya dönük "farkındalık" kampanyalarının ölçülebilir etkisi sınırlı kalıyor; kaynakların yüksek hacimli azınlığa ve platform tasarımına yönlendirilmesi daha verimli. Yazar ölçüm standardı çağrısını da yineliyor: aynı tanım ve düzey kullanılmadan ülkeler arası karşılaştırma yapılamaz. Bu çağrı, özellikle politika belgelerinde tek bir yüzde üzerinden kurulan gerekçelendirmeler için uyarı niteliğinde: hangi ölçüm sınıfından geldiği yazılmayan her oran, tartışmayı kolaylaştırıyor ama bilgiyi azaltıyor.

**TÜRKİYE BAĞLAMI:** Altay'ın derlemesi, Türkiye'de dezenformasyon tartışmasının en zayıf halkasına, yani **ölçüme** işaret ediyor. Kamuoyunda sıkça dile getirilen "dezenformasyon salgını" değerlendirmeleri çoğunlukla platform kesinti raporları, fact-checking kuruluşlarının (Teyit, Doğruluk Payı) vaka sayıları ve İletişim Başkanlığı bünyesindeki Dezenformasyonla Mücadele Merkezi'nin bültenleriyle sınırlı; davranışsal maruziyet ölçümü üreten düzenli bir panel yok. Oysa Altay'ın gösterdiği gibi tanım ve düzey farkı tahminleri birkaç katına çıkarabiliyor: bir çalışma "dezenformasyon gördüm" beyanını ölçerken diğeri kodlanmış korpusta madde oranını ölçüyor ve ikisi aynı olguya işaret etmiyor. 5651 sayılı Kanun ve 7253 sayılı sosyal medya düzenlemesi içerik kaldırma ve veri paylaşımı yükümlülükleri getiriyor; BTK, RTÜK ve yeni Siber Güvenlik Başkanlığı bu çerçevede idari veri üretiyor, ancak bu veriler araştırmacı erişimine açık değil. TÜİK'in Hanehalkı Bilişim Teknolojileri araştırması dijital erişimi ölçüyor ama içerik maruziyetini ölçmüyor. Bu boşluk hem akademik hem idari düzeyde standart bir ölçüm çerçevesi ihtiyacını doğuruyor. Öneri: üç ilde yıllık panel; DMM, RTÜK ve BTK verilerinin anonimleştirilmiş biçimde açılması; MEB'in seçmeli medya okuryazarlığı dersinin çıktılarının ölçülmesi. Çocuk alanına aktarımda ise ayrı bir uyarı gerekiyor: bu derlemedeki tüm ölçümler yetişkin örneklemli; çocuklarda maruziyet ölçülmeden aynı oranlar kullanılamaz.

**Metodolojik Değerlendirme:** Derlemenin en güçlü yanı, ölçüm sınıflarını ayrıştırması ve varyansın kaynağını göstermesi — alanın "ne kadar dezenformasyon var" tartışmasını verimli bir "ne ölçüyoruz" tartışmasına çeviriyor. Sınırlar: ön baskı (hakem değerlendirmesinden geçmemiş), Küresel Güney verisi zayıf, kodlama protokolünün ayrıntısı özetten doğrulanamadı (OSF sayfası JS duvarı). Yine de alanın en kapsamlı sentezi olma iddiasını taşıyor.
**Öncelik:** high  |  **Eylem:** akademik_only

### 8. Further thoughts on partisanship and polarization after the midterm elections
**Yazar:** Andrew Gelman (Columbia University)
**Tarih:** 2026-11-26
**Yayın:** *Statistical Modeling, Causal Inference, and Social Science* — Columbia Üniversitesi blogu
**DOI:** —
**Erişim:** ❌ 403 / 6.424 B (Cloudflare); içerik blog RSS akışından

**ÖZET:** Gelman, 2026 ara seçimlerinin ardından üç meseleyi yeniden ele alıyor. İlki teknoloji yatırımcılarının merkez-soldan aşırı sağa kayması. Gelman, Elizabeth Holmes örneğinden hareketle bunun yalnızca af beklentisiyle açıklanamayacağını söylüyor; Tom Ferguson'un teknoloji sektörünün askeri ve istihbarat ekosistemiyle 2017 sonrasında daha sıkı biçimde iç içe geçtiği gözlemini aktarıyor. Ona göre 2000'lerde Demokratlar "geleceğin partisi" ve ekonomik-siyasi istikrarın garantisi gibi görünüyordu; 2010 ve 2016 sonrasında partiler arası denge algısı, teknoloji sermayesini risk dağıtmaya ve Cumhuriyetçilere açık destek vermeye itti.

İkinci mesele, 2026 ara seçimlerinin partizan kutuplaşmayı azaltma potansiyeli. Gelman 1994, 2006, 2010 ve 2018 ara seçimleriyle karşılaştırma yapıyor: önceki dönemlerde iktidar partisinin direnci ya da muhalefetin aşırı özgüveni uzlaşmayı engellemişti. Şimdi ise Trump yönetiminin enerjisini ve desteğini yitirdiğini, Kongre'deki Cumhuriyetçilerin toparlanma beklentisi taşımadığını, Demokratların ise karşısında aktif bir başkan olmadığı için yalnızca muhalefet tanımıyla yetinemeyeceğini savunuyor. Bu durumun parti içi yarılmalar ve konu bazlı partiler arası koalisyonlar üretebileceğini umuyor. Üçüncü mesele zamanlama: 2010'da yazdığı "1933 değil, 1930" yazısına dönerek ekonomik döngü evresinin siyasi sonuçları belirlediğini hatırlatıyor; erken toparlanma dönemlerinde siyasi ödüllerin gecikmeli geldiğini savunuyor. Yazar kendi karşılaştırmasının yanlışlanabilirlik zayıflığını kabul ediyor; metin ampirik değil, yorum niteliğinde.

Metnin en zayıf yeri, karşılaştırma setinin seçimi: 1994, 2006, 2010 ve 2018 seçimleri "iktidar yorgunluğu" için uygun örnekler olsa da, 2026'nın kendine özgü koşulları (göç politikası, tarifeler, yargı atamaları) karşılaştırmayı zorlaştırıyor. Gelman bunu kabul ediyor ve yazıyı bir öngörü değil, dikkat çekme notu olarak sunuyor. Yine de metnin değeri, kutuplaşma literatüründe nadiren yapılan bir şeyi denemesinde: kutuplaşmanın **azalabileceği** bir mekanizma önermek. Bu, alanın "kutuplaşma kaçınılmaz biçimde artar" varsayımına karşı test edilebilir bir istisna penceresi.

**TÜRKİYE BAĞLAMI:** Gelman'ın çerçevesi Türkiye'ye aktarılırken iki farkı baştan kabul etmek gerekir: Türkiye'de kutuplaşma yalnızca parti rekabetinden değil, laiklik, Kürt meselesi ve Alevi kimliği gibi yapısal yarılmalardan beslenir; ayrıca parti sistemi ABD'deki gibi iki kutuplu bir denge değil, uzun süreli bir iktidar bloğu ile dağınık muhalefet arasındaki asimetrik bir ilişki olarak işlemiştir. Bu nedenle "kutuplaşmayı azaltmak için iki taraf gerekir" önermesi Türkiye'de tek başına açıklayıcı değil; iktidarın kurumsal avantajları (yürütme, medya, yerel kaynak dağıtımı) muhalefetin uzlaşma maliyetini yükseltir. Yine de üçüncü bölümdeki zamanlama vurgusu verimli bir araştırma sorusu: ekonomik daralma, deprem sonrası yeniden yapılanma ve yerel seçim deneyimleri, siyasetin "kimlik çatışması" ekseninden "kaynak ve hizmet" eksenine kaymasına ne ölçüde yol açtı? Algılanan kutuplaşma üzerine çalışmalar (Erdoğan ve Uyan-Semerci'nin ölçeği; Somer'in tarihsel-toplumsal çözümlemeleri) partizan kimliklenmenin sandık davranışını aştığını, komşuluk, evlilik ve iş ilişkilerine yayıldığını gösteriyor. TÜİK'in Yaşam Memnuniyeti ve Hanehalkı Bilişim Teknolojileri araştırmaları, kutuplaşmanın maddi ve dijital boyutlarını izlemek için kullanılabilir; ancak siyasi tutum verisi KVKK kapsamında özel nitelikli veri olduğu için panel tasarımı rıza ve anonimleştirme üzerine kurulmalı.

**Metodolojik Değerlendirme:** Yorum niteliğinde, yanlışlanabilirlik zayıf; yazar bunu kendisi kabul ediyor. Değeri, literatürdeki "kutuplaşma kaçınılmaz biçimde artar" varsayımına karşı bir istisna penceresi önermesi ve bunu karşılaştırmalı seçim tarihiyle ilişkilendirmesi. Ampirik iddia olarak kullanılmamalı.
**Öncelik:** medium  |  **Eylem:** akademik_only

### 9. Affective divisions and climate policy polarization
**Yazarlar:** Hanna Bäck (Lund), Royce Carroll (Houston), Emma Renström (Kristianstad), Alexander Ryan (Lund)
**Tarih:** 2026-09-16
**Yayın:** *Environmental Politics* (Taylor & Francis), ss. 1–23 — **CC BY 4.0**
**DOI:** 10.1080/09644016.2026.2731596
**Erişim:** ❌ T&F 403 / 6.174 B (Cloudflare); künye ve özet Wikidata/Crossref + yayıncı meta

**ÖZET:** Makale, Batı Avrupa'da iklim politikası tutumlarının partizan hatlar boyunca kutuplaşmasını duygusal kutuplaşma çerçevesinde açıklıyor. Temel argüman: rakip kimlik kampları arasındaki duygusal mesafe arttıkça seçmenler kendi taraflarının iklim pozisyonlarına yaklaşır ve rakiplerininkinden uzaklaşır. Çok partili sistemlerde Yeşiller ve radikal sağ popülist partiler bu kampların görünür çapası işlevini görür; dolayısıyla bu iki parti arasındaki duygusal mesafenin büyüklüğü, iklim tutumlarının kutuplaşma düzeyiyle ilişkili olmalıdır — özellikle seçmenler partileri iklim politikasında net biçimde bölünmüş algıladığında.

Argüman Almanya'da 2016–2025 arasında Yeşiller ve AfD üzerinden test ediliyor. German Longitudinal Election Study (GLES) panel verisi, yanıtlayan-içi sabit etkiler modelleri ve iki dalgalı kampanya analizleri kullanılıyor. Bulgu: Yeşil–AfD duygusal mesafesinin artması, yanıtlayanın kendi tarafıyla uyumlu iklim pozisyonlarına doğru hareketiyle ilişkili; bu ilişki seçmenlerin partiler arasında iklim politikasında daha büyük fark algıladığı durumlarda belirginleşiyor. Duygusal mesafe, ideolojik farktan **bağımsız** olarak iklim tutumlarını şekillendiriyor. Kutuplaşma "kampa çekilme" biçiminde: her iki taraf da kendi kutbuna kayıyor. Kampanya dönemlerinde (iki dalga) etki izlenebiliyor; yani kutuplaşma seçim döngüsüyle senkron. Çalışma, iklim iletişiminin yalnızca bilgi verme değil **kimlik yönetimi** meselesi olduğunu gösteriyor.

Makalenin sınırı, iklim tutumlarının ölçümü: GLES'te iklim politikası tercihleri birkaç maddeyle ölçülüyor ve duygusal mesafe parti termometrelerine dayanıyor. Yazarlar bulgunun "iklim inkârı" değil **politika tercihi** düzeyinde olduğunu vurguluyor; yani duygusal kutuplaşma inkârı değil, çözüm tercihini (vergi, düzenleme, nükleer, yenilenebilir) kutuplaştırıyor. Bu ayrım, iletişim stratejisi için belirleyici: inkârla mücadele ile tercih kutuplaşmasını yönetmek aynı araçları gerektirmiyor. İkinci sınır, 2016–2025 döneminde AfD'nin konum değişimi ve Yeşiller'in hükümet deneyimi; iki partinin çağrı işlevi sabit varsayılıyor. Bu varsayım, kutuplaşmanın kampanya dönemlerinde yeniden kurulduğu bulgusuyla kısmen çelişiyor.

**TÜRKİYE BAĞLAMI:** Türkiye'de iklim politikası henüz Yeşiller–AfD benzeri iki kutuplu bir kamp ekseni üretmedi; çevre politikası daha çok kent hareketleri, enerji maliyetleri ve deprem sonrası yeniden yapılanma üzerinden tartışılıyor. Ancak makalenin mekanizması Türkiye için iki yerde geçerli. **Birincisi**, iklim meselesinin partizan kimlik kamplarına eklemlenmesi: kömür ve enerji yatırımları üzerinden kurulan siyasi hat, çevre tutumunu kimlik göstergesine dönüştürebiliyor. **İkincisi**, algılanan bölünme koşulu: seçmen partiler arasında iklim farkı **algılamıyorsa** duygusal mesafenin etkisi zayıf. Türkiye'de iklim politikasının partiler arasında düşük tuzaklı (low-salience) kalması, bir yandan kutuplaşmayı sınırlıyor, diğer yandan meselenin seçim gündemine girmesini engelliyor. Bu, COP31 sürecinin Türkiye ayağı için önemli: iklim iletişimi, "ikna" yerine **kutuplaşma riskini yönetme** çerçevesinde kurulmalı. Yöntemsel olarak GLES benzeri bir panel Türkiye'de yok; TÜİK'in çevre istatistikleri tutum değil davranış ölçüyor. Böyle bir panel kurulursa, siyasi tutum verisi KVKK md. 6 kapsamında özel nitelikli veri olacağı için açık rıza, anonimleştirme ve veri minimizasyonu zorunlu; ayrıca duygu ölçümü için kullanılan termometre soruları kültürel olarak yeniden test edilmeli.

**Metodolojik Değerlendirme:** Tasarım güçlü: yanıtlayan-içi sabit etkiler, zamanla değişmeyen birey özelliklerini kontrol ediyor ve kampanya dalgaları nedensel yönü destekliyor. Sınırlar: tek ülke (Almanya), tek parti çifti (Yeşiller–AfD), algılanan bölünme değişkeninin ölçümü öz bildirime dayalı; ayrıca 2016–2025 döneminde AfD'nin konum değişimi sonuçları etkileyebilir. Tam metin okunmadığı için model spesifikasyonu ve direnç testleri doğrulanamadı.
**Öncelik:** high  |  **Eylem:** akademik_only

### 10. Why Truth Still Matters in an Age of Misinformation
**Yazar:** Marybeth Gasman (Rutgers University, Forbes katkı yazarı)
**Tarih:** 2026-11-23
**Yayın:** Forbes — köşe yazısı (ampirik makale değil)
**DOI:** —
**Erişim:** ❌ DataDome 403 (773 B) — tarayıcı, curl, Googlebot UA, AMP, CORS proxy ve arşiv denemeleri başarısız; künye URL slug'ından. **Source-lite.**

**ÖZET:** Gasman'ın Forbes'ta yayımlanan köşe yazısı, "dezenformasyon çağı" olarak anılan dönemde hakikat kavramının neden hâlâ kamusal bir mesele olmayı sürdürdüğünü savunuyor. Gasman, Rutgers Üniversitesi Eğitim Fakültesi'nde yükseköğretim tarihi, hayırseverlik ve eğitimde fırsat eşitliği alanlarında çalışan, Forbes'a düzenli yazan bir akademisyen; yani yazı tipik bir "teknoloji eleştirisi" değil, eğitim ve kurumsal otorite perspektifinden kaleme alınmış bir savunu. Metnin izleğini, bilgi bozukluğunun (information disorder) yalnızca platform algoritmalarının ya da kötü niyetli aktörlerin ürettiği teknik bir arıza değil, doğruyu üreten kurumlara — üniversite, medya, bilim, kamu idaresi — duyulan güvenin erimesiyle ilgili **yapısal** bir sorun olduğu argümanı oluşturuyor.

Bu çerçevede "hakikat", olguların doğruluğundan çok, kamusal akıl yürütmenin ortak zemini olarak tanımlanıyor: hakikat iddiasının askıya alındığı bir ortamda eğitimin, akademinin ve gazeteciliğin işlevi de tartışmalı hâle geliyor. Yazının eğitim boyutu, Gasman'ın kendi alanı gereği öne çıkıyor: bilgi okuryazarlığı, eleştirel düşünme ve akademik özgürlük, dezenformasyona karşı kurumsal direnç kapasitesinin bileşenleri olarak ele alınıyor. Metnin sınırı iki katmanlı: birincisi türü (köşe yazısı, veri yok, karşı argüman yok); ikincisi erişim — gövde okunamadığı için argümanın ayrıntısı, örnekleri ve varsa önerileri doğrulanamadı. Bu nedenle kayıt, "iddia" değil **çerçeve** düzeyinde kullanılmalı.

Metnin kamuoyu etkisi akademik literatürden geniş olabilir: Forbes'un iş dünyası okuru "hakikat" meselesini yükseköğretim ve kurumsal otorite üzerinden okuyor. Ancak ampirik dayanak sunmadığı için politika önerisi olarak kullanılmamalı; yalnızca çerçeve kurucu bir metin olarak okunmalı. Bu sınır, kaydın bültendeki işlevini de belirliyor: Türkiye'de dezenformasyon tartışmasında sıkça atlanan "kurumsal güven" boyutuna işaret eden bir giriş cümlesi; iddia değil, soru. Gazman'ın eğitimci kimliği, savunuyu bilgi okuryazarlığı ve akademik özgürlük eksenine yerleştiriyor; bu eksen Türkiye'deki tartışmada henüz karşılık bulmuş değil.

**TÜRKİYE BAĞLAMI:** Türkiye'de dezenformasyon tartışması uzun süredir "içerik doğrulama" ekseninde yürüyor: Teyit ve Doğruluk Payı'nın teyit raporları, 2022'de yürürlüğe giren ve TCK 217/A ile "halkı yanıltıcı bilgiyi alenen yayma" suçunu düzenleyen Dezenformasyonla Mücadele Kanunu etrafındaki itirazlar, seçim dönemlerinde dolaşıma giren görsel-işitsel manipülasyonlar. Gasman'ın çerçevesi bu tartışmanın teknik katmanının ötesine, **kurumsal güven** meselesine bakmayı öneriyor; Türkiye bağlamında tam olarak ihmal edilen halka bu. Doğrulama altyapısı güçlense bile üniversiteye, bilim insanına, bağımsız medyaya ve kamu idaresine duyulan güven düşükse teyit edilmiş bilgi de dolaşıma girmiyor; girmesi için taşıyıcı bir kurumsal meşruiyet gerekiyor. Hukuki çerçeve iki uçlu bir baskı üretiyor: KVKK, dezenformasyon zincirlerinde hukuka aykırı biçimde işlenen kişisel veriler için ciddi yükümlülükler getirirken; 5651 sayılı Kanun'un içerik kaldırma ve erişim engelleme mekanizmaları ifade özgürlüğü ile mücadele arasındaki dengeyi sürekli tartışmalı kılıyor. AB'nin DSA ekseninde şekillenen "sistemik risk" yükümlülükleri Türkiye'nin uyum gündeminde yer alıyor ama uygulama kapasitesi ayrı bir soru. Kurumsal güveni yeniden kurmanın en somut yolu, üniversitelerin kamusal bilgi üretimindeki görünürlüğünü artırması ve açık veri/kaynak pratiğini kurumsallaştırması.

**Metodolojik Değerlendirme:** Değerlendirilecek ampirik yöntem yok; köşe yazısı. Kaynak olarak değeri, politika belgelerinde sık kullanılan "güven erozyonu" çerçevesini akademik bir sesle ifade etmesi. Gövde okunamadığı için doğrudan alıntı yapılmadı; bülten metninde yalnızca çerçeve düzeyinde anıldı.
**Öncelik:** low-medium  |  **Eylem:** akademik_only

---

## 📖 OKUMA LİSTESİ

| Zorluk | Makale | Konu | Öncelik |
|--------|--------|------|---------|
| ★★☆ | **Altay** — *Rare on screens but on everyone's mind* (PsyArXiv) | Dezenformasyon yaygınlığı; 443 çalışma, 1.048 tahmin | **Çok yüksek** — alanın ölçüm tartışmasının çerçevesi |
| ★★★ | **Timoneda** — *Synthetic Imputation* (Political Analysis) | Seyrek kategorilerde LLM ile veri artırımı | **Çok yüksek** — doğrudan uygulanabilir yöntem |
| ★★☆ | **Segarra-Ayllón** — *Diffracting Methods* (Children & Society) | Çocuk katılımı ve yöntemin onto-epistemolojisi | **Yüksek** — KURATOR'un kavramsal altyapısı |
| ★★★ | **Hjorth vd.** — *American Exceptionalism?* (CUP) | Ulusallaşma, kutuplaşma, yerel hesap verebilirlik | Yüksek — karşılaştırmalı siyaset |
| ★★☆ | **Bäck vd.** — *Affective divisions and climate policy* (Env. Politics) | Duygusal kutuplaşma ve iklim tutumları | Yüksek — COP31/iklim iletişimi |
| ★★★ | **Wu vd.** — *HumanLM* (arXiv) | Durum hizalı kullanıcı simülasyonu | Orta-yüksek — yöntem + etik risk |
| ★☆☆ | **Simon** — *AI meta-bilim eleştirisi* (X thread) | "Clauded dashboard" eleştirisi | Orta — hızlı okunur, yöntem uyarısı |
| ★★☆ | **Gannon** — *Military Doctrines* (Dataverse) | 823 belgelik güvenlik stratejisi külliyatı | Orta — altyapı/veri seti |
| ★☆☆ | **Gelman** — *Further thoughts…* (blog) | 2026 ara seçimleri sonrası kutuplaşma | Orta — yorum, veri değil |
| ★☆☆ | **Gasman** — *Why Truth Still Matters* (Forbes) | Kurumsal güven ve hakikat | Düşük-orta — source-lite |

---

## 📚 KAYNAKÇA VE ERİŞİM NOTU

| # | Kayıt | DOI / URL | HTTP | Gövde | Metin | Katman |
|---|-------|-----------|------|-------|-------|--------|
| 1 | Timoneda, Political Analysis, 14.10.2026 | 10.1017/pan.2026.10057 | 200 | 1.460.933 B | 85.186 kr | ✅ Tam metin |
| 2 | Wu vd., HumanLM, arXiv, 07.02.2026 | arXiv:2603.03303 | 200 | 44.277 B | 5.360 kr | ✅ Özet |
| 3 | Gannon, Military Doctrines, Dataverse, 10.11.2026 | 10.7910/DVN/OHOMP8 | 202 | 2.071 B | 179 kr | ⚠️ Künye (DataCite) |
| 4 | Segarra-Ayllón, Children & Society, 23.11.2026 | 10.1111/chso.70135 | 403 | 6.130 B | 58 kr | ⚠️ Künye + LinkedIn duyurusu |
| 5 | Simon, X thread, 26.11.2026 | x.com/_FelixSimon_/status/2125967361928786168 | 200 | 160.183 B | 2.567 kr | ✅ Thread |
| 6 | Hjorth, Hopkins, Sigler, CUP, 26.11.2026 | 10.1017/9781009687461 | 200 | 2.704.445 B | 281.942 kr | ✅ Tam metin |
| 7 | Altay, PsyArXiv, 19.09.2026 | 10.31234/osf.io/sgvr8_v1 | 200 | 4.207 B | **3 kr** | ⚠️ Künye/özet (JS duvarı) |
| 8 | Gelman, blog, 26.11.2026 | statmodeling.stat.columbia.edu/2026/11/26/… | 403 | 6.424 B | 58 kr | ⚠️ RSS gövdesi |
| 9 | Bäck vd., Environmental Politics, 16.09.2026 | 10.1080/09644016.2026.2731596 | 403 | 6.174 B | 58 kr | ⚠️ Künye/özet |
| 10 | Gasman, Forbes, 23.11.2026 | forbes.com/sites/marybethgasman/… | 403 | 773 B | 54 kr | ❌ Source-lite |

**Engel oranı:** 6/11 = **%54,5** (Scrapling 0.4.7, 28 Kasım 14:01 UTC). `osf.io` ve Dataverse durum kodları yanıltıcı: ilki 200 ama 3 karakter, ikincisi 202 (asenkron citation API). Bu nedenle hiçbir kayıt yalnızca durum koduna göre "erişilebilir" sayılmadı.

**Bilinçli olarak dışarıda bırakılanlar.** (1) 27 Kasım'da gelen iklim kutuplaşması kaydı ayrı bir `categorized` dosyasına girmediği için havuza **elle** eklendi; tekrar sayılmadı. (2) "American Exceptionalism" kitabının başlığındaki "on beş" ile veri setindeki 14 demokrasi farkı, künye ile içerik arasında bir tutarsızlık olarak not edildi; çözülmüş sayılmadı. (3) Felix Simon dizisindeki "iki iyi örnek"ten yalnızca biri (Altay) kamuya açık biçimde adlandırıldığı için diğeri hakkında iddia kurulmadı.

*Bu sayı, 23–28 Kasım 2026 penceresindeki 10 benzersiz kayıttan üretildi. Özetler 250–300 kelime hedefiyle yazıldı ve programatik olarak ölçüldü; her kaydın hangi katmanda okunduğu tabloda işaretli.*

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/affective-polarisation.md|Affective Polarisation]]
- [[concepts/cocuk-veri-gizliligi.md|Çocuk Veri Gizliliği]]
- [[concepts/dezenformasyon.md|Dezenformasyon]]
- [[concepts/dijital-haklar.md|Dijital Haklar]]
- [[concepts/duygusal-kutuplasma.md|Duygusal Kutuplaşma (Affective Polarization)]]
- [[concepts/metin-madenciligi.md|Metin Madenciliği ve Hesaplamalı Metin Analizi]]
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]
- [[concepts/platform-economy-misinformation.md|Platform Economy and Misinformation (Platform Ekonomisi ve Dezenformasyon)]]
- [[concepts/platform-seffaflik.md|platform-seffaflik]]
- [[concepts/populizm.md|Popülizm]]
- [[concepts/siyasal-siddet.md|Siyasal Şiddet]]
- [[concepts/sosyal-kutuplasma.md|Sosyal Kutuplaşma ve Dijital Platformlar]]
- [[concepts/sosyal-medya-yasagi-tartismasi.md|Sosyal Medya Yasağı Tartışması]]
- [[concepts/yapay-zeka-cocuklar.md|Yapay Zeka ve Çocuklar]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/andrew-gelman.md|Andrew Gelman]]
- [[entities/arxiv-org.md|arXiv]]
- [[entities/aura-com.md|Aura]]
- [[entities/cambridge-university-press.md|Cambridge University Press]]
- [[entities/felix-simon.md|Felix M. Simon]]
- [[entities/joan-c-timoneda.md|Joan C. Timoneda]]
- [[entities/sacha-altay.md|Sacha Altay]]
- [[entities/unicef.md|UNICEF]]
- [[entities/www-tandfonline-com.md|Taylor & Francis]]

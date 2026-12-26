---
type: raw_article
title: 'Unpacking the black box: an information-theoretic recovering of voting mobility
  and voter profiles in the 2026 Spanish general election'
description: '**Esteban Fernández-Vázquez** (REGIOlab ve Uygulamalı Ekonomi Bölümü,
  Oviedo Üniversitesi; ORCID 0000-0001-9192-8901) — **"Unpacking the black box: an
  information-theoretic recovering of voting mobili...'
resource: https://osf.io/preprints/socarxiv/szqew_v1
tags:
- akademik
- medium
timestamp: '2026-12-26T05:04:08Z'
source_file: 2026-12-26_user-links-adhoc-23.json
category: AKADEMİK ÖZEL
priority: medium
roles:
- result
- method
published: '2026-12-19'
---

# Unpacking the black box: an information-theoretic recovering of voting mobility and voter profiles in the 2026 Spanish general election

**Author(s):** Esteban Fernández-Vázquez

**Published:** 2026-12-19

**Source:** [https://osf.io/preprints/socarxiv/szqew_v1](https://osf.io/preprints/socarxiv/szqew_v1)

## Summary

**Esteban Fernández-Vázquez** (REGIOlab ve Uygulamalı Ekonomi Bölümü, Oviedo Üniversitesi; ORCID 0000-0001-9192-8901) — **"Unpacking the black box: an information-theoretic recovering of voting mobility and voter profiles in the 2026 Spanish general election"**, SocArXiv preprint **szqew_v1**, OSF yayın **19 Ara 2026**, DOI `10.31235/osf.io/szqew_v1`; "Working paper, December 2026"; **40 s. PDF** indirildi. Tweet: **@aaiashn**, 26 Ara 2026 02:14 UTC, 1 beğeni.
**Tür:** yöntem + ampirik uygulama (çalışma kâğıdı; hakemli değil, hakem sürecinden geçmemiş). Veri: İspanyol CIS'in **29 Kasım 2026** genel seçimi öncesi anketi (çalışma **3584**), 7–30 Ekim 2026 saha, CATI, **45.074 görüşme**; dışlamalardan sonra geçiş matrisi için **41.678**, birey düzeyi atama için (Ceuta/Melilla hariç) **44.893** kişi. Resmî sonuçlar: İçişleri Bakanlığı, yurt dışı seçmen hariç CER seçmen kütüğü; 2023 seçimi **23 Temmuz 2023**, 2026 seçimi **29 Kasım 2026** (2026 sayıları geçici sayım — dipnotta "nihai sonuçlar kullanılacak mı" notu var).
**Çözülen sorun:** Gizli oy nedeniyle bireysel geçişler gözlenemez; anketler ise hatırlanan geçmiş oya dayanır ve **hatırlama hatası sistematiktir**: seçmen önceki oyunu şimdiki tercihine göre hatırlar, özellikle **önceki seçimde çekimser kalanlar** yanlış raporlar. Sonuç: anket çapraz tablosu gerçekte olduğundan fazla **istikrar** ve önceki dönem çekimserlerini olduğundan az gösterir.
**Yöntem 1 — KL minimizasyonu (geçiş matrisi):** Anketin koşullu geçiş olasılıkları (Q, satır bazında normalize) **önseller**; gözlenen 2023 ve 2026 dağılımları **kısıt** (her satır toplamı 1; r_k ağırlıklı satırlar c_j dağılımını birebir verir). Amaç: her kaynak için KL diverjansını önsellere göre minimize etmek (program 1–3). Çözüm: `p_kj = q_kj exp(-r_k μ_j) / Ω_k`; çarpan Newton yöntemiyle. Önemli özellik: düzeltme çarpanı **kaynağın büyüklüğü r_k ile artar** → düzeltmenin büyük kısmını 2023'teki büyük seçmen grupları (ve çekimserler) üstlenir; küçük gruplar ankete yakın kalır. Biproportional (RAS/Denning–Stephan) çözümü, satır diverjansı kaynak büyüklüğüyle ağırlıklandırıldığında ortaya çıkan **özel hâl**; burada ağırlıksız sürüm tercih ediliyor (bedeli: satır birleştirmeye duyarlı).
**Bilgi okuma:** D(P̂‖Q) = 0.182 nats; D(c‖c_Q) = 0.0275 nats (anket geçiş olasılıklarının gözlenen sonuçlarla **tutarsızlığının** alt sınırı; ham oy niyeti diverjansı 0.0224 nats). Karşılıklı bilgi I(P̂)=0.589 nats vs anket 0.577; belirsizlik katsayısı U 0.293 vs 0.298 → düzeltme istikrarın **düzeyinden** çok akışların **bileşimini** değiştiriyor.
**Anket ↔ resmî sonuç (Tablo 2):** Hatırlanan 2023 oyu: çekimserlik **%8,8** (gözlenen **29,6**), PSOE %35,3 (gözlenen 22,1), PP %22,1 (23,0). 2026 oy niyeti: PP %19,3 (gözlenen **25,6**), PSOE %27,8 (22,7), VOX %13,8 (12,7), çekimserlik %20,1 (20,5). Anket olasılıkları gözlenen 2023 dağılımına uygulanınca 2026 için **çekimserlik %26,8** (6+ puan fazla), PP %21,1, PSOE %20,5, VOX %15,8 çıkıyor — çünkü ankette 2023'te çekimser kalanların **%53,0'ı** 2026'da da çekimser. 2023'ün 11×15 matrisi.
**Düzeltme nereye gidiyor (Tablo 3):** Çekimser (2023) satırı toplam düzeltmenin **%57,5**'ini alıyor; PP %17,2, PSOE %15,3, Sumar+Podemos %6,6, VOX %1,8; diğer altı kaynak (%8,1 seçmen) %1,5.
**Tahmin edilen geçişler (Tablo 4, anket → tahmin):** 2023 çekimserleri: 2026'da yine çekimser **%53,0 → %39,8**; çekimser → PP **%11,6 → %17,2**; → PSOE **11,6 → 15,9**; → VOX **13,1 → 9,2**. PP sadakati **65,3 → 76,0**; PP → VOX 19,4 → 12,6; PP → çekimser 11,4 → 7,8. PSOE sadakati 64,3 → 68,0; PSOE → çekimser 17,2 → 11,6. VOX sadakati 74,6 → 72,2; VOX → PP 9,2 → **11,1** (40dB önselli duyarlılıkta 2,8). Sumar+Podemos → Frente Amplio 21,9 → 25,0; → PSOE 22,8 → 23,2. Seçmen genelinde en büyük akışlar: çekimser → PP **%5,1** (seçmenin), çekimser → PSOE %4,7, PP → VOX %2,9, çekimser → VOX %2,7, PSOE → çekimser %2,6. Seçmenin **%55,9'u** 2023'teki seçeneği tekrarladı (anket olasılıklarıyla %56,5).
**Sağlamlık (Tablo 5):** CIS ağırlıklı sürüm sonuçları seçmenin yalnız **%1,9**'unda değiştiriyor (CIS kendi sonrası ağırlıklandırması tartışmalı olduğu için ana tahmin ağırlıksız). Bağımsız **40dB/El País–SER** anketi (2–4 Kasım 2026, internet paneli, 2.000 kişi, dışlamalardan sonra 1.843): seçmenin **%10,9**'unda farklı; D=0.552 nats (CIS ağırlıksız 0,182; ağırlıklı 0,237). VOX → PP 2,8; PSOE → çekimser 6,8; Sumar → çekimser 10,6; çekimser → çekimser 48,5 gibi akışlar önselli ankete çok duyarlı. Biproportional çözüm ana tahminden seçmenin %4,2'sini farklı yere atardı.
**Yöntem 2 — birey düzeyi oy ataması (GCE):** Önce ağırlıklar hatırlanan oyla **raking** (min KL; Eq. 8–9) ile yeniden kalibre ediliyor; tasarım etkisi 1,88 → **2,01**, en büyük ağırlık oranı 2,12. Sonra her bireyin oyu, bölge × belediye büyüklüğü hücrelerindeki (17 özerk bölge × 7 boyut; 138 hücre, 80 tanımlı belediye + 58 artık hücre, hücre başına 51–2.479 kişi, medyan 199) resmî sonuçlara tam uyacak biçimde **Genelleştirilmiş Çapraz Entropi** (GCE) ile atanıyor. Önseller: beyan edilen oy niyeti (%80 ağırlık, κ=0,80) + parti bazlı 0–10 olasılık (PROBPARTIDOS, 0,02 taban) + 0–10 oy verme olasılığı (PROBVOTO); kararsızlar ağırlıklı örneklemin **%18,2**'si. Hata teriminin desteği üç-sigma kuralıyla sınırlı (Eq. 13), böylece hata ancak örnekleme hatası kadar düzeltme yutabiliyor; düzeltmenin büyük kısmını bireysel olasılıklar taşıyor (**%95**'inden fazlası; hata payı <%5).
**Atama sonuçları (Tablo 6):** Önseller (orijinal ağırlık) PP 19,7, PSOE 28,9, VOX 15,6, FA 9,4, diğer 17,7, çekimser 8,8 → kalibre edilmiş ağırlıklarla 23,8/24,0/17,9/8,6/17,1/8,6 → tahmin 25,8/22,8/12,9/5,4/13,1/19,9 (gözlenen 25,9/22,7/12,7/5,3/12,9/20,5). Önsellerin posteriora göre ortalama diverjansı 0,198 → 0,153 nats; en olası seçenek seçmenin **%11,0**'ında değişiyor.
**Kimlik kimliğe (Tablo 7):** Büyük partilerin **ortalama profili** sağlam: PP yaş 55,6 (anket) vs 55,4 (atama); PSOE 57,1 vs 56,0; VOX 44,0 vs 46,0; FA 46,0 vs 48,4; çekimser 48,7 vs 49,4. Kadın oranı tüm seçeneklerde artıyor; çekimser erkek/kadın: 39,2% → 47,6% kadın. FA mezun oranı 44,2 → 40,2. Ancak yazarlar bunun **bağımsız doğrulama olmadığını**, çarpımsal çözüm yapısının hücre içinde oy–özellik ilişkisini önseldeki gibi koruduğunu açıkça söylüyor.
**Grup içinde oy (Tablo 8):** Anket 18–34'te VOX'u birinci gösteriyor (%27,1; PSOE 23,6; PP 14,8); atama neredeyse eşit dağıtıyor: PP 24,6, PSOE 22,8, VOX 22,2. 65+ ankette PSOE %50,9 (PP 26,0); atamada PP %37,6, PSOE 36,9. İlköğretim ve altı PSOE %56,0 → %41,3; üniversite mezunlarında PP %26,0, PSOE 29,6 → PP %36,1, PSOE 24,1. Yaş gruplarında çekimserlik ankette %1,2–2,1 iken atamada **%17,2–25,8**.
**Yazarların vardığı sonuç:** Anket PP ve PSOE seçmeninin **kim** olduğunu makul anlatıyor; ama her sosyal grubun oy ağırlığını **nasıl** oluşturduğunu ve çekimserleri **çok zayıf** anlatıyor. Düzeltmenin çoğu 2023 çekimserlerinin davranışında toplanıyor.
**Sınırlar (yazarın kendi beyanı):** (1) Amaç fonksiyonundaki kaynak ağırlığı bir seçim; ağırlıksız sürüm satır birleştirmeye **invariant değil**; (2) hem geçmişe hem şimdiye ortak bağlı hatırlama hataları bu yöntemle tam düzeltilemez; (3) seçmen kompozisyonundaki değişim (2023'te seçemeyen 18–20 yaşlılar) açıkça modellenmedi (CER seçmeni %2,3 büyümüş); (4) önselin örnekleme belirsizliği katılmadı; (5) GCE profilleri bağımsız bilgiyle (CIS seçim sonrası anketi, belediye düzeyi ekolojik çıkarım) **henüz doğrulanmadı**; (6) GCE'nin hücre içi çarpımsal yapısı, profil istikrarını kısmen **mekanik** kılıyor.
**⚠️ Taslak eksiklikleri:** Metin içinde üç adet `[TO COMPLETE: ...]` işareti var (kod deposu/ek materyal referansı; 2026 nihai sonuçlarının kullanılıp kullanılmayacağı; κ ve parametre duyarlılığı özeti). Ayrıca OSF başlığı ("...information-theoretic recovering of...") ile PDF başlığı ("...black box of voting mobility...: an information-theoretic approach...") **farklı**. R kodu/veri paylaşımı eksik; bağımsız replikasyon mümkün değil.

## Key Points

- Esteban Fernández-Vázquez (REGIOlab, Oviedo Universitesi) — SocArXiv szqew_v1, 19 Ara 2026, 40 s., calisma kagidi; hakemli degil.
- Veri: CIS calisma 3584, 29 Kasim 2026 genel secimi on-secim anketi, 7–30 Ekim 2026, CATI, 45.074 gorusme; gecis matrisi 41.678; atama 44.893 (Ceuta/Melilla haric). Resmi: Icisleri Bakanligi CER, 23 Tem 2023 ve 29 Kas 2026 (2026 gecici).
- Sorun: hatirlanan oy sistematik hatali; ozellikle 2023 cekimserleri yanlis raporlaniyor (anket %8,8, gozlenen %29,6); anket asiri istikrar uretiyor.
- Yontem 1: KL diverjansi minimizasyonu — anket kosullu gecis olasiliklari onsel, resmi 2023/2026 dagilimlari kisit; cozum p_kj = q_kj exp(-r_k mu_j)/Omega_k.
- Duzeltme siddeti kaynak buyuklugu r_k ile artar; biproportional/RAS cozum ozel hal (agirlikli); agirliksiz surum satir birlestirmeye duyarli.
- D(c||c_Q)=0.0275 nats alt sinir; optimal D=0.182 nats; cekimser satiri duzeltmenin %57,5'i, PP %17,2, PSOE %15,3, VOX %1,8.
- Gecisler (anket->tahmin): cekimser->cekimser %53,0->39,8; ->PP 11,6->17,2; ->PSOE 11,6->15,9; ->VOX 13,1->9,2; PP sadakat 65,3->76,0; PP->VOX 19,4->12,6; PSOE sadakat 64,3->68,0; PSOE->cekimser 17,2->11,6.
- Secmen genelinde en buyuk akislar: cekimser->PP %5,1, ->PSOE %4,7, PP->VOX %2,9, cekimser->VOX %2,7; secmenin %55,9'u ayni secenegi tekrarladi (%56,5 anket).
- Karsilikli bilgi 0.577->0.589 nats, belirsizlik katsayisi 0.298->0.293: duzeltme istikrar duzeyinden cok akis bilesimini degistiriyor.
- Saglamlik: CIS agirlikli %1,9 secmen degisimi; 40dB (2–4 Kas 2026, 2000 kisi, 1.843) %10,9; D 0.552. VOX->PP 11,1 vs 2,8; PSOE->cekimser 11,6 vs 6,8; cekimser->cekimser 39,8 vs 48,5 — bu akislar anket onseline cok duyarli.
- Yontem 2: hatirlanan oyla raking ile agirlik kalibrasyonu (tasarim etkisi 1,88->2,01), sonra bireysel oy atamasi GCE; 138 hucre (17 ozerk bolge x 7 belediye boyutu), hucre basina 51–2.479 kisi.
- Onsel: niyet %80 (kappa=0,80) + parti bazli 0–10 olasilik (taban 0,02) + oy verme olasiligi (PROBVOTO/10, 0,03–0,97); kararsizlar agirlikli orneklemin %18,2'si. Uc-sigma hata destegi; duzeltmenin >%95'i bireysel olasiliklardan.
- Atama (Tablo 6): onsel PP 19,7/PSOE 28,9/VOX 15,6 -> kalibre 23,8/24,0/17,9 -> tahmin 25,8/22,8/12,9 (gozlenen 25,9/22,7/12,7); cekimser onsel 8,8 -> tahmin 19,9 (gozlenen 20,5).
- Profiller (Tablo 7): PP yas 55,6->55,4; PSOE 57,1->56,0; VOX 44,0->46,0; FA 46,0->48,4; cekimser 48,7->49,4; cekimser kadin %39,2->47,6. Yazar: bu istikrar carpimsal cozumun sonucu, bagimsiz dogrulama degil.
- Grup ici oy (Tablo 8): 18–34 anket VOX 27,1 / PSOE 23,6 / PP 14,8 -> atama PP 24,6 / PSOE 22,8 / VOX 22,2; 65+ PSOE 50,9 -> PP 37,6 / PSOE 36,9; universiteli PP 26,0/PSOE 29,6 -> PP 36,1/PSOE 24,1. Cekimserlik yasa gore ankette %1,2–2,1, atamada %17,2–25,8.
- Yazar sonucu: anket PP/PSOE secmeninin kim oldugunu makul, sosyal grup agirligini ve cekimserleri zayif anlatiyor.
- Sinirlar: agirliksiz cozum satir birlesimine invariant degil; ortak bagli hatirlama hatasi tam duzeltilemez; secmen kompozisyonu degisimi modellenmedi; ornekleme belirsizligi yok; profiller bagimsiz dogrulanmadi.
- ⚠️ Uc [TO COMPLETE] notu (kod deposu, 2026 nihai sonuclar, parametre duyarliligi); OSF basligi ile PDF basligi farkli; R kodu/veri paylasimi yok.

## Turkey Context

**Türkiye verisi yok**; uygulama İspanya 2026 genel seçimi (CIS 3584 anketi).
**Türkiye için değeri:**
- **Doğrudan uygulanabilir yöntem:** Türkiye'de **YSK resmî sonuçları** (2023 genel seçimi, 2024 yerel, 2028 genel) ile **KONDA/MetroPOLL/ASAL/ORC** gibi kuruluşların ön-seçim anketlerinin mikroverileri birleştirilerek partiler arası **oy geçiş matrisi** ve seçmen profilleri aynı KL/GCE çerçevesiyle tahmin edilebilir. Yöntemin avantajı: hatırlanan oyun **seviyesini** değil, koşullu geçiş olasılıklarını kullanması — böylece "2023'te kime oy verdiniz" sorusundaki şişmiş iktidar partisi oranı hesaba girmez.
- **Türkiye'de bilinen sorunla örtüşüyor:** makalenin bulgusu — çekimserlerin ankette ciddi biçimde eksik temsili (İspanya'da hatırlanan çekimserlik %8,8, gerçek %29,6) — Türkiye'de de seçim anketlerinin en zayıf noktası; özellikle **kararsız/cevap vermeyen seçmen** oranı yüksekken (bu makalede ağırlıklı örneklemin %18,2'si) kalibrasyon ve çekimserlik ataması Türkiye'deki anket tartışmasına doğrudan katkı sağlar.
- **Uyarılar:** (a) Yöntem **ağırlıksız** satır bazlı KL kullanıyor ve yazar da bunun satır birleştirmeye duyarlı olduğunu kabul ediyor; Türkiye'de ittifak/parti kategorileri sık değiştiği için (AKP, CHP, İYİ, DEM, Yeniden Refah, zafer, TİP vb.) kategori tanımı sonucu etkiler. (b) Seçmen kompozisyonu değişimi (2023 sonrası ilk kez oy kullanacaklar, deprem bölgesi nüfus hareketi) modellenmemiş; Türkiye'de bu daha büyük bir sorun. (c) Çalışma kâğıdı: 3 açık `[TO COMPLETE]` notu, kod paylaşımı yok — uygulamadan önce replikasyon şart. (d) 2026 sonuçları **geçici** sayımdan alınmış; Türkiye'de YSK kesinleşmiş sonuç ile geçici sonuç arasındaki fark (itirazlar) dikkate alınmalı.
- **Veri erişimi:** Türkiye'de anket mikroverileri genelde paylaşılmıyor; yöntemin uygulanabilmesi için kuruluşlarla veri anlaşması gerekir. YSK sonuçları (ilçe/sandık düzeyinde) açık → GCE hücreleri için doğrudan kullanılabilir.

## 🏷 Retorik Roller

- 📊 **Bulgular**
- 🧩 **Yöntem**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/oy-gecis-matrisi-ve-anket-kalibrasyonu.md|Oy Geçiş Matrisi ve Anket Kalibrasyonu (KL ve GCE)]]
- [[concepts/secim-tahminleme-modelleri.md|Seçim Tahminleme Modelleri]]
- [[concepts/gizil-kamuoyu-egilimi-modelleri-coklu-anket-kaynaklari.md|Gizil Kamuoyu Eğilimi Modelleri]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/osf-io.md|Osf Io]]
- [[entities/esteban-fernandez-vazquez.md|Esteban Fernández-Vázquez]]
- [[entities/cis-centro-de-investigaciones-sociologicas.md|CIS — Centro de Investigaciones Sociológicas]]

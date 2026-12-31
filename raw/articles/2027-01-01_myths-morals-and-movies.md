---
type: raw_article
title: Myths, Morals, and Movies
description: '**Stelios Michalopoulos** (Brown University, CEPR, NBER) & **Christopher
  Rauh** (IAE-CSIC, Barcelona School of Economics, University of Cambridge, CEPR)
  — **"Myths, Morals, and Movies"**, *American Ec...'
resource: https://www.aeaweb.org/articles?id=10.1257/aer.20240410
tags:
- akademik
- high
timestamp: '2026-12-31T10:35:36Z'
source_file: 2026-12-30_user-links-adhoc-60.json
category: AKADEMİK ÖZEL
priority: high
roles:
- result
published: '2027-01-01'
---

# Myths, Morals, and Movies

**Author(s):** Michalopoulos & Rauh

**Published:** 2027-01-01

**Source:** [https://www.aeaweb.org/articles?id=10.1257/aer.20240410](https://www.aeaweb.org/articles?id=10.1257/aer.20240410)

## Summary

**Stelios Michalopoulos** (Brown University, CEPR, NBER) & **Christopher Rauh** (IAE-CSIC, Barcelona School of Economics, University of Cambridge, CEPR) — **"Myths, Morals, and Movies"**, *American Economic Review* **117(1)**, Ocak 2027, s. **47–91**; DOI `10.1257/aer.20240410`; JEL C45, D91, L82, Z11, Z13. **Açık çalışma kâğıdı sürümü:** Cambridge Working Papers in Economics **2412 / Janeway Institute WP** (v2, **8 Eyl 2026**), NBER WP 32220 (önceki başlık "Movies", Mart 2024). Tweet (31 Ara 2026, 10:15 UTC, @gaveltri, 1 RT): "Computational methods are now part of social science research… nice example just published" — **makale Ocak 2027 sayısında, çevrimiçi erken görünüm** ✅.

⚠️ **Erişim:** AER tam metni **ödeme duvarı** (AEA login); sayısal ayrıntılar **açık CWPE v2** çalışma kâğıdından okundu (276k karakter); yayınlanmış AER sürümüyle **küçük farklar** olabilir. Tweet "just published" diyor; çalışma kâğıdı **2024'ten beri** dolaşımda.

**Soru:** Sinemada gişe başarısı yalnız pazarlama, yıldız, türle mi açıklanıyor; yoksa **izleyicinin kendi kültürel/toplumsal anlatı geleneğiyle** örtüşme de belirleyici mi? "Gastronomi kanıtı": Yunan tragedyası → İran/Hint draması → İtalyan commedia dell'arte → komedi gişesi; **Japonya anime ↔ Bunraku/Kabuki**. Hipotez: **"atalardan gelen hikâyeye benzeyen film daha çok gişe yapar"**.

**Veri ve yöntem:**
- **Berezkin (2015) folklor/mitoloji kataloğu:** **958 sözlü gelenek**, **2.564 motif** (Michalopoulos & Xue 2021'de ekonomiye girmiş).
- **IMDb** olay örgüsü özetleri (İngilizce) + **Box Office Mojo** hasılat/sinema verisi; **1995–2019**, **28.806 film**.
- **İki benzerlik ölçüsü:** (a) **embedding** (Universal Sentence Encoder, film özeti ↔ motif metinleri, kozmoz içi benzerlik), (b) **topic** (LDA, 20 konu) → film-motif benzerliği; standartlaştırılmış (ort. 0, ss 1).
- **Tasarım:** film **içi** (movie FE) ülke/ay farkları; kontrol: yıl, tür, bütçe, oyuncu-yönetmen, dağıtıcı, ülke×yıl; **screening** için ikili sonuç; ABD'de **Google Trends** (DMA düzeyi).
- **Ahlaki değerler:** filmlerden **GPT-4 ile çıkarılan** risk-alma, intikam/öç, göreli **toplumsal cinsiyet yanlılığı** ölçümleri (filmde kadın karakterlerin "baskın/aktif/zeki" vs "boyun eğen/cinsel/naif" tasviri); ülke normları: **kadın işgücüne katılım** (LFP), **ATA folklorunda kadın/erkek rolleri**, anket vb.

**Bulgular:**
- **Global folklor benzerliği:** +1 ss → film hasılatı **+0,18 log puanı** (embedding) / **+0,21** (topic); film **gösterim ülkesi sayısı** +**0,09 / +0,10** log → **~0,64 ek ülke**.
- **Film-içi ülke karşılaştırması (benchmark, 13.927 film FE):** katsayı **~0,17 log**; **Oster (2019) düzeltmesi 0,15 ve delta 10,5** → gözlenmeyen değişkenlerin bunu tamamen açıklaması için **10 kat** daha güçlü korelasyon gerekir.
- **Büyüklük:** 1 ss folklor benzerliği ≈ **~10 milyon $** ek hasılat (50 milyon $ bütçede) ≈ **log(bütçe) 0,20 ss** etkisi; medyan oyuncudan **60.–68. yüzdelik dilime** karşılık gelir.
- **Ahlaki değerler — cinsiyet:** film başına **+1 birim göreli kadın yanlılığı** hasılatı **+%5** artırıyor; **kadın LFP'si 25 puan düşük** bir ülkede (Yeni Zelanda → İtalya) bu avantaj **neredeyse sıfırlanıyor**; aynı film, folkloru kadını ikincil konumda gösteren ülkelerde **daha az** kazanıyor.
- **Risk-alma:** riski kutsayan filmler **riskli/emtia toplumlarında** (Yeni Zelanda, İzlanda) daha çok gişe yapıyor; ahlaki değer uyumsuzluğu hasılatı düşürüyor. **İntikam** için benzer (Oster delta: risk −14,5; cinsiyet 3,4; öç 10,69).
- **ABD içi:** **Google Trends** aramaları, **ataların hikâyesiyle örtüşen** filmlerde DMA'da **daha yüksek**; cinsiyet normları (kadın LFP) DMA farklarında da yönlü.

**Yorum:** Sinema izleyicisi "evrensel bir estetik" değil, **kendi kültürel mirasının ahlaki gramerini** arıyor; "kültür" yalnız bir artık değil, **talep eğrisinin şekillendiricisi**. Yazarlar bunu "kültürel kimliği pekiştirme" (cultural identity reinforcement) olarak okuyor: ataların hikâyesinin modern uyarlamasını izlemek **kimliği onaylıyor**.

**Neden önemli (kamuoyu/medya çalışmaları için):** (1) **Kültürel değerler ve tercih** arasındaki bağ **zayıf araçsallaştırılmadan** — 100+ ülkede, film-içi, bütçe kontrollü — gösteriliyor; (2) **"kültürel uyum"** ölçümü **LLM/GPT** ile yapılıyor: "risk/öç/cinsiyet" gibi ahlaki kodlar **ölçülebilir** hale geliyor; (3) **DMA/Google Trends** kanıtı **iç geçerlilik** için güçlü; (4) "kültür ekonomisi" literatürüne **tarihsel süreklilik** (Berezkin motifleri) ekliyor; (5) **politika**: kültürel içerik kotaları, kamu yayıncılığı, film teşvikleri — "ulusal kültür" söyleminin **ölçülebilir** karşılığı.

**Sınırlar/eleştiri:** (1) **Gözlemsel** — elbette "kültür" bir nedensellik değil; **Oster delta** makul ama **seçili değişkenler** (tür, bütçe, oyuncu) yeterli değilse ters-nedensellik (başarılı filmlerin motifleri seçilmesi) dışlanamaz. (2) **Folklor veri kümesi 958 gelenek, 2.564 motif** — kapsayıcılığı ve temsil gücü tartışmalı (Berezkin kataloğu **bölgesel ağırlıklı**; Orta Doğu/Anadolu, Kuzey Avrupa dışı gelenekler seyrek). (3) **Motif→film benzerliği** iki yöntemle (embedding + LDA) ölçülüyor; ikisi de **metin/özet üzerinden**, görsel/dramaturjik benzerliği yakalamıyor. (4) **GPT-4 ile ahlaki kodlama** — modelin kendi kültürel yanlılığı ve **geçerlilik** endişesi; insan kodlamasıyla karşılaştırma sınırlı (ek analizlerde). (5) **Box Office Mojo hasılatı** — büyük stüdyolardan gelen veriler; **kayıt dışı** ve **bölgesel eksik** açılışlar yok. (6) **Film-içi FE** ile aynı filmin farklı ülkelerdeki **farklı gelirini** açıklıyor; **niş pazarlara** genellenebilirliği sınırlı. (7) **Yalnız Hollywood/İngilizce özet** — "local films" iddiası **dış repertuar** için test edilmiyor; motive ölçüsü **globl folklor** normları, **ülkenin kendi pop kültürü** değil. (8) **Türkiye** örneği yalnız örneklemde bir ülke; **kendi sineması (Yeşilçam, Yavuz Turgul, Koreografi)** için test yok. (9) **AER** hakemli ama **çalışma kâğıdı v2** ile yayınlanmış sürüm arasında **sayısal farklar** olabilir; bu sayfa WP'den. (10) **"Kültür"ün ölçülmesi** ile **davranış** arasındaki köprü, ahlaki kodların **bireysel düzeyde** mı (anket) makro mı (LFP) temsil edildiğine duyarlı — özellikle **cinsiyet** için LFP, film gösteriminde ölçüm güncelliği.

## Key Points

- Michalopoulos & Rauh, 'Myths, Morals, and Movies', AER 117(1) Ocak 2027, 47-91, DOI 10.1257/aer.20240410; acik WP: CWPE 2412 (v2 8 Eyl 2026), NBER WP 32220.
- Berezkin (2015) folklor katalogu: 958 sozlu gelenek, 2.564 motif; IMDb ozetleri + Box Office Mojo; 1995-2019, 28.806 film.
- Iki benzerlik olcusu: USE embedding + LDA topic; film FE ile ulke/ay ici karsilastirma.
- Global folklor benzerligi +1 ss -> hasılat +0.18 log (embedding) / +0.21 (topic); ulke sayisi +0.64 ulke.
- Film-ici benchmark: 0.17 log (13.927 film), Oster delta 10.5; 1 ss ~ 10 milyon $ (50M butce) ~ log(butce) 0.20 ss.
- Cinsiyet: +1 birim kadin yanliligi -> +5% hasılat; kadın LFP 25 puan dusuk ulkede avantaj sifirlaniyor; folklor normlariyla da tutarli.
- Risk-alma ve intikam: filmlerin ahlaki mesaji ulke normlariyla uyumluysa daha cok gişe (Oster delta: risk -14.5, cinsiyet 3.4, oc 10.69).
- ABD Google Trends DMA: ata hikayesiyle ortusen filmde arama daha yuksek; kadin LFP DMA farklarinda da yonlu.
- Veri/olcum: GPT-4 ile ahlaki kodlama; AER tam metni odeme duvari, sayilar WP v2'den.

## Turkey Context

**Türkiye, makalenin örnekleminde bir ülke olarak geçiyor** (Gladiator örneği: "Türkiye'de cinsiyet normları kadına karşı daha az olumlu" → film daha yüksek domestik pay alıyor) — ama **Türk sineması ayrı test edilmiyor**. Türkiye için:

- **Kendi folkloru ↔ Türk sineması:** Anadolu sözlü geleneği (Dede Korkut, aşık hikâyeleri, masallar, Karagöz/ortaoyunu) ile **Yeşilçam'dan 2000'ler sonrası** filmler arasındaki motif/ahlak örtüşmesi hiç ölçülmedi; **Berezkin kataloğu** Türkiye'ye ait motifler içeriyor mu bilinmiyor. Bu, **Yunan tragedyası→drama gişesi** türünden bir "Türk folkloru→gişe" çalışması için doğrudan taslak.
- **Ahlaki değerler ve seyirci:** Türkiye'de **"risk-alma"** ve **"intikam"** temalı filmlerin bölgesel (DMA benzeri: İstanbul vs Anadolu) farkları test edilebilir; **kadın LFP** ile **cinsiyet normları** arasındaki ilişki bölgeler arası **çok yüksek farklar** gösteriyor → makalenin cinsiyet bulgusu Türkiye'de **daha büyük etki** verebilir.
- **Politika:** Yazarın "kültürel içerik kotaları / kamu yayıncılığı" çıkarımı Türkiye'de **TRT ve yerli yapıma destek** tartışmasında kullanılabilir; ancak **folklor kataloğunun temsil gücü** ve **resmî kültür politikası** ile **piyasa** farklı.
- **Uyarı:** Makale **Hollywood/İngilizce** eksenli; Türkiye'de **yerli film** verisi yok; aktarım hipotez düzeyinde.

## 🏷 Retorik Roller

- 📊 **Bulgular**

---

## 🔗 İlgili Bağlantılar
### 🧠 İlgili Kavramlar
- [[concepts/folklor-motifleri-ve-kulturel-talep.md|Folklor Motifleri ve Kültürel Talep]]
- [[concepts/kulturel-evrim.md|Kültürel Evrim]]
### 🏛 İlgili Kurum/Kişiler
- [[entities/stelios-michalopoulos.md|Stelios Michalopoulos]]
- [[entities/christopher-rauh.md|Christopher Rauh]]
### 🧠 İlgili Kavramlar
- [[concepts/olcum-araclari.md|Ölçüm Araçları (Polarization Measurement)]]

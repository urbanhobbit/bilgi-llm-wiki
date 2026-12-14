---
type: entity
title: University of Chicago Press
description: 'Chicago Üniversitesi''nin akademik yayınevi; sosyal bilimlerde "Chicago Studies in American Politics" gibi serilerle monografi yayımlıyor. Kitap sayfaları press.uchicago.edu altında, dergiler journals.uchicago.edu altında.'
tags:
- yayinevi
- akademik-yayincilik
- abd
timestamp: '2026-12-14T02:22:00Z'
created: 2026-12-14
updated: 2026-12-14
sources:
- raw/articles/2027-03-01_mobilized-how-bipartisan-interest-groups-advance-d.md
confidence: high
---
# University of Chicago Press

Chicago Üniversitesi'nin akademik yayınevi. Sosyal bilimlerde özellikle **American politics**, kamu politikası ve siyaset kuramı alanlarında monografi yayımlıyor; *Chicago Studies in American Politics* serisi bu alanda referans kabul ediliyor.

## Altyapı ayrımı (önemli)

- `press.uchicago.edu` → **kitaplar** (ürün sayfası formatı: `/ucp/books/book/<imprint>/<harf>/<id>.html`)
- `journals.uchicago.edu` → **dergiler** (ayrı entity: [[entities/journals-uchicago-edu.md|journals.uchicago.edu]])

İki alan adı aynı kuruma ait olsa da farklı yayın altyapısı; karıştırılırsa kitap kaydı dergi entity'sine bağlanır.

## Kitap sayfasında ne var, ne yok

| Var | Yok |
|---|---|
| Tanıtım metni, içindekiler, tanıtım alıntıları | Özet/abstract (kitapta normal) |
| Sayfa sayısı, görsel/tablo sayısı, telif yılı | DOI (çoğu kitap Crossref'e kayıtlı değil) |
| ISBN (cloth / paper / e-book), seri adı | Tam metin (kapalı erişim) |
| Yazar sayfasında unvan + biyografi | Çıkış tarihi (bazen yalnızca yazar sayfasında: "March 2027") |

## Bu wiki'deki kitap

[[raw/articles/2027-03-01_mobilized-how-bipartisan-interest-groups-advance-d.md|Mobilized (Amy D. Meli, Mart 2027)]] — Chicago Studies in American Politics; kavramsal çerçeve [[concepts/iki-partili-cikar-gruplari.md|İki Partili Çıkar Grupları ve Depolarizasyon]].

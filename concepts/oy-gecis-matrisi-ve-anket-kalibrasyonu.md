---
type: concept
title: "Oy Geçiş Matrisi ve Anket Kalibrasyonu (KL ve GCE)"
description: "Anketlerin koşullu geçiş olasılıklarını resmî sonuçlara KL diverjansı ile uyarlama ve bireysel oyu Genelleştirilmiş Çapraz Entropi ile atama: hatırlanan oy hatası, çekimserlik ve seçmen profili (Fernández-Vázquez 2026)."
tags:
- kavram
- secim-anketleri
- oy-gecisleri
- ekolojik-cikarim
- anket-kalibrasyonu
- kullback-leibler
- capraz-entropi
timestamp: '2026-12-26T05:10:00Z'
created: 2026-12-26
updated: 2026-12-26
sources:
- raw/articles/2026-12-19_unpacking-the-black-box-an-information-theoretic-r.md
related:
- secim-tahminleme-modelleri
- gizil-kamuoyu-egilimi-modelleri-coklu-anket-kaynaklari
confidence: medium
---
# Oy Geçiş Matrisi ve Anket Kalibrasyonu (KL ve GCE)

**Kaynak:** Fernández-Vázquez (2026), SocArXiv `10.31235/osf.io/szqew_v1` — çalışma kâğıdı; İspanya 29 Kasım 2026 genel seçimi uygulaması.

## Sorun

Gizli oy bireysel geçişleri gözlemeyi engeller. Anketlerde hatırlanan önceki oy sistematik hatalı: seçmen geçmiş oyunu şimdiki tercihine göre hatırlar; özellikle önceki seçimde çekimser kalanlar eksik raporlanır (anket %8,8, gerçek %29,6). Anket çapraz tablosu bu yüzden fazla istikrar gösterir.

## Yöntem 1: KL diverjansı ile geçiş matrisi

- Anketin koşullu geçiş olasılıkları (satır normalize) önsel Q; resmî 2023 ve 2026 dağılımları kısıt (r_k ağırlıklı satırlar c_j'yi birebir verir).
- Amaç: her kaynak için KL diverjansını minimize etmek.
- Çözüm: p_kj = q_kj exp(-r_k μ_j) / Ω_k. Düzeltme, kaynağın büyüklüğü r_k ile artar; büyük gruplar düzeltmenin çoğunu üstlenir, küçük gruplar ankete yakın kalır.
- Biproportional (RAS) çözümü, satır diverjansı kaynak büyüklüğüyle ağırlıklandırıldığında özel hâl; ağırlıksız sürüm satır birleştirmeye duyarlı.
- D(c||c_Q) = 0,0275 nats anketin sonuçlarla tutarsızlığının alt sınırı; optimum D = 0,182 nats.

## Yöntem 2: GCE ile bireysel oy ataması

- Önce ağırlıklar hatırlanan oyla raking ile kalibre edilir (tasarım etkisi 1,88 → 2,01).
- Sonra her bireyin oyu, bölge ve belediye büyüklüğü hücrelerindeki (138 hücre) resmî sonuçlara uyacak biçimde Genelleştirilmiş Çapraz Entropi ile atanır.
- Önseller: beyan edilen niyet (%80, κ = 0,80), parti bazlı 0–10 olasılık, oy verme olasılığı; kararsızlar ağırlıklı örneklemin %18,2'si.
- Üç-sigma hata desteği: hata yalnız örnekleme hatası kadar düzeltme yutabilir; düzeltmenin %95'inden fazlasını bireysel olasılıklar taşır.

## İspanya 2026 bulguları

- Çekimser (2023) satırı düzeltmenin %57,5'i; PP %17,2; PSOE %15,3; VOX %1,8.
- 2023 çekimserleri: 2026'da yine çekimser %53,0 → %39,8; çekimser → PP %11,6 → %17,2; → PSOE 11,6 → 15,9; → VOX 13,1 → 9,2.
- PP sadakati 65,3 → 76,0; PSOE 64,3 → 68,0; PP → VOX 19,4 → 12,6.
- Seçmenin %55,9'u 2023 seçeneğini tekrarladı (anket %56,5).
- Büyük partilerin ortalama profili sağlam; sosyal grup içindeki oy dağılımı ve çekimser profili değişiyor. 18–34: ankette VOX 27,1, atamada PP 24,6 / PSOE 22,8 / VOX 22,2. Çekimserlik yaş gruplarında ankette %1,2–2,1, atamada %17,2–25,8.
- Duyarlılık: CIS ağırlıklı sürüm %1,9; bağımsız 40dB anketi %10,9 seçmen değişimi; VOX → PP 11,1 vs 2,8, çekimser → çekimser 39,8 vs 48,5.

## Sınırlar

Ağırlıksız çözüm satır birleştirmeye invariant değil; ortak bağlı hatırlama hatası tam düzeltilemez; seçmen kompozisyonu değişimi modellenmedi; örnekleme belirsizliği katılmadı; profiller bağımsız doğrulanmadı; metinde üç [TO COMPLETE] notu var.

## İlgili Makaleler

- [[raw/articles/2026-12-19_unpacking-the-black-box-an-information-theoretic-r.md|Fernández-Vázquez (2026) — Unpacking the black box]]

## İlgili

- [[concepts/secim-tahminleme-modelleri.md|Seçim Tahminleme Modelleri]]
- [[concepts/gizil-kamuoyu-egilimi-modelleri-coklu-anket-kaynaklari.md|Gizil Kamuoyu Eğilimi Modelleri]]
- [[entities/esteban-fernandez-vazquez.md|Esteban Fernández-Vázquez]]
- [[entities/cis-centro-de-investigaciones-sociologicas.md|CIS — Centro de Investigaciones Sociológicas]]

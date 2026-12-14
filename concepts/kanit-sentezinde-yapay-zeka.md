---
type: concept
title: 'Kanıt Sentezinde Yapay Zekâ (AI in Evidence Synthesis)'
description: 'Sistematik derleme ve kanıt değerlendirme süreçlerinde LLM kullanımı: hız kazancı gerçek, ama beyan, doğrulama ve insan denetimi mimarisi kurulmadan güvenilirlik iddiası kurulamıyor.'
tags:
- kavram
- yapay-zeka
- yontem
- saglik-politikasi
- kanit-sentezi
timestamp: '2026-12-14T03:15:00Z'
created: 2026-12-14
updated: 2026-12-14
sources:
- raw/articles/2026-11-30_uspstf-ai-is-fast-but-is-it-trustworthy-for-system.md
related:
- yapay-zeka-yonetisimi
- yapay-zeka-ile-bilimsel-modelleme
- saglik-dezenformasyonu
confidence: medium
---

# Kanıt Sentezinde Yapay Zekâ

## Sorun

Sistematik derleme, tanımı gereği **yeniden üretilebilir** olmalı: arama stratejisi, dahil etme kriterleri, kodlama ve sentez adımları belgelenir ki başka bir ekip aynı sonuca varabilsin. LLM bu zincirin herhangi bir halkasına girdiğinde üç şey bozulur:

1. **Yeniden üretilebilirlik** — aynı istem farklı çalıştırmada farklı çıktı verir; sıcaklık, model sürümü, bağlam penceresi belgelenmezse tekrar imkânsız
2. **Denetlenebilirlik** — model "bu 12 çalışmayı dışladım" dediğinde kararın gerekçesi yoktur; hakem göremez
3. **Hata görünürlüğü** — AI çıktısı akıcı olduğu için hata *makul* görünür; insan yazımındaki tutarsızlık kadar göze batmaz

## Kurumsal vaka (USPSTF, Kasım 2026)

ABD Koruyucu Hizmetler Görev Gücü'nün tartışması, bu gerilimin kurumsal düzeyde nasıl göründüğünü belgeliyor:

| Taraf | Pozisyon |
|---|---|
| **Hız tarafı** | AHRQ Ekim 2026'da ödül yarışması açtı: analiz süresini 'bir yıldan fazla'dan 'saatlere' indirme hedefi (~$7,95 M) |
| **Kanıt tarafı** | Sei Lee: "bu yöntemlerin güvenilir olduğunu gösteren veri istiyorum" |
| **Deneyim** | EPC'ler AI'ı zaten kullanıyor; 'her aşamada insan döngüde' (Lin) |
| **Uyarı** | Chou: AHRQ fonlu bazı AI projeleri "oldukça yanıltıcı veya hatalı" |

## Tasarlanması gereken üç şey

1. **Beyan mimarisi** — çıktının neresinde AI kullanıldığı etiketlenmeli ("AI destekli" ibaresi), çünkü beyan edilmeyen AI kullanımı, kalitesi ne olursa olsun denetlenemez.
2. **İnsan halkası sayısı** — Karlsberg'in önerisi: iki bağımsız gözden geçirici + anlaşmazlıkta üçüncü hakem. Tek gözden geçirici, AI'ın hatasını yakalamaz; çünkü hata *ikna edici* biçimde sunulur.
3. **Çekişmeli derleme** — Murthy'nin önerisi: aynı soruyu farklı kriterlerle bağımsız ekiplere kurdurmak; iki sonuç ayrışıyorsa fark, sorunun çerçevelenmesinden geliyordur.

## Kapasite ironisi

AHRQ'nun personeli 2025 başındaki ~300'den 2026 yazında 74'e düştü (HHS verileri, KFF aktarımı — bağımsız doğrulanamadı). Aynı kurum, aynı dönemde AI ile süreci hızlandırmayı vaat ediyor. Bu, AI'ın **kapasite açığını kapatma** değil, **kapasite kaybını gizleme** işlevi görme riskini doğuruyor — Jennifer Lin'in "fil ortada" dediği nokta.

## Aktarım ilkesi

Kanıt sentezinde AI kullanımı bir **araç** sorunu değil, bir **kurumsal tasarım** sorunu. Doğru soru "AI bu derlemeyi yapabilir mi?" değil; "AI kullanıldığında hangi halka denetlenebilir kalır?" sorusudur.

## Türkiye notu

Sağlık Bakanlığı rehber üretimi, TÜSEB/AHYK karar destek süreçleri ve sağlık teknolojisi değerlendirmesi aynı eşikte. Türkiye'de eksik olan **beyan mimarisi**: kurumlar AI kullanımını beyan etmeden çıktı yayımlıyor, dolayısıyla hata yakalayacak ikinci halka yok. AI, kadro daralmasının gerekçesi değil telafisi olarak konumlandırılırsa buradaki hata tekrarlanır.

Bkz. [[concepts/yapay-zeka-yonetisimi.md|Yapay Zekâ Yönetişimi]], [[concepts/yapay-zeka-ile-bilimsel-modelleme.md|Yapay Zekâ ile Bilimsel Modelleme]].

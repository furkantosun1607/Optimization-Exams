---
title: IEEE makale, sonuç üreten kod ve grafik özet teslim planı
category: project
sources:
  - Kullanıcının 2026-12-10 tarihli mesajında paylaştığı dönem projesi yönergesi
  - https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/
  - https://events.ieee.org/planning-basics/ieee-conference-publications/publishing-information-for-ieee-conference-authors/
updated: 2026-12-10
tags: [paper, ieee, graphical-abstract, reproducibility, delivery, evidence]
---

# Üç teslimi aynı kanıt zincirinden üretmek

> **Durum:** Teslim tasarımıdır; makale, deney kodu ve grafik özet henüz üretilmedi. Zorunlulukların kaynağı [paylaşılan yönergedir](project-requirements.md). Bu sayfadaki dosya adları, bütçeler ve komut arayüzleri gelecekteki uygulama önerileridir.

## 1. Dar ama güçlü ana hikâye

Önerilen ana soru: **Gerçek sınav verisinde, aynı zaman bütçesi altında MILP ve Greedy+SA hangi koşullarda daha kaliteli fizibil çizelge üretiyor; kaliteyi alt sınır ve kaynak kullanımıyla nasıl açıklıyoruz?** Greedy başlangıç referansıdır. Tek ek soru seçilecekse az değişiklikle yeniden çizelgeleme uygundur; veri veya süre yetmezse temel karşılaştırmanın tamamlanması önceliklidir.

Katkı cümlelerini sonuç gelmeden vaat olarak yazma. Planlanan katkı üç parçadır: kurum varsayımlarını açık bir MILP'e dönüştürmek; bütün yöntemler için bağımsız fizibilite/puan kontrolü kurmak; aynı koşullarda kalite–süre–kaynak ödünleşimini ölçmek. Bunlar literatürde ilk olma iddiası değildir.

## 2. IEEE şablonu ve 10 sayfa bütçesi

Dersin özel şablonu varsa onu kullan. Henüz verilmediyse **başlangıç önerisi** olarak IEEE konferans Word veya LaTeX şablonu seçilebilir; [IEEE Author Center](https://conferences.ieeeauthorcenter.ieee.org/write-your-paper/authoring-tools-and-templates/) her iki seçeneğe yönlendirir. Şablonun örnek açıklamalarını nihai dosyadan çıkar; bu uyarı [IEEE'nin yayıncı yönergesinde](https://events.ieee.org/planning-basics/ieee-conference-publications/publishing-information-for-ieee-conference-authors/) de yer alır. Bu ders teslimi için IEEE'ye yayın başvurusu, telif formu, ORCID veya PDF eXpress zorunluluğu çıkarılmaz.

Aşağıdaki **önerilen alan bütçesi** 9,5 sayfa + 0,5 sayfa düzenleme payıdır. Sayfa kesirleri yerleşim hedefidir; başlıkların mutlaka ayrı sayfada başlaması gerekmez. Kaynakça dahil toplamı 10 içinde tutma planlama varsayımı benimsenir.

| Bölüm | Sayfa hedefi | İçerik ve kanıt |
|---|---|---|
| Başlık/yazarlar, Abstract ve Index Terms | 0,7 | Önerilen 150–250 kelimelik özet: problem, yöntem, veri, ölçülmüş ana bulgu ve sınırlama |
| I. Introduction | 0,8 | Kurum problemi, neden önemli, sınırları belirli katkı ve araştırma soruları |
| II. Related Work | 0,7 | Aynı problem profiliyle karşılaştırma; 3–5 ilgili yöntem/çalışma, künye doğrulaması |
| III. Problem Formulation | 1,6 | Kararlar, amaç ve temel kısıtlar; kısa notasyon tablosu ve kapsam |
| IV. Method | 1,2 | Greedy, MILP ve SA gerekçesi; oda onarımı, durdurma ve sözde kod |
| V. Experimental Setup | 0,9 | Veri profili, boyutlar, ağırlıklar, bütçe, seed, donanım, sürümler ve baseline |
| VI. Results and Discussion | 2,1 | Fizibilite/kalite/süre/bound; seçilen genişletme veya duyarlılık; başarısızlıklar |
| VII. Conclusion and limitations | 0,4 | Sorulara kanıtla cevap; veri ve model sınırları, gelecek iş |
| References ve AI beyanı | 1,1 | Gerçekten kullanılan kaynaklar; AI yardımının somut açıklaması |
| Düzenleme payı | 0,5 | Taşan şekil/tablo/kaynakça için rezerv |

Alan daralırsa önce tekrarlanan teori ve algoritma çeşitliliğini azalt; kısıt varsayımlarını, başarısız koşuları veya kaynakçayı gizleme. Ayrıntılı parametre ve tüm koşu kayıtları kod paketinde kalabilir; makale temel deneyi anlamak için yeterli bilgi taşımalıdır. Ek dosyanın sayfa sınırından muaf olduğu varsayılmaz.

## 3. Makale için asgari sonuç seti

Bu set önerilen proje kapsamıdır; yönergede sabit şekil/tablo sayısı yoktur.

| Kimlik | Makale çıktısı | Dayandığı kayıt | Cevap verdiği soru |
|---|---|---|---|
| T1 | Veri/instance özellikleri | Veri manifesti ve ön işleme özeti | Gerçekte hangi problem çözüldü? |
| T2 | Yöntem sonuçları | Bütün planlanmış koşular ve bağımsız validator | Fizibilite, maliyet ve süre nasıl değişiyor? |
| F1 | Zaman–en iyi fizibil maliyet | Zaman damgalı best-so-far kaydı | İyileştirme hangi hızda geliyor? |
| F2 | Kaynak veya seçilen genişletme analizi | Aynı instance'ın kontrollü varyantları | Kalitenin bedeli ve kurumsal etkisi ne? |

Küçük örneklerde LP/best-bound karşılaştırması T2'de verilebilir; sonlu alt sınır yoksa `NA` yazılır. Ayrı bir şekle gerek olmayabilir. Her sayısal iddia, yalnız tablo ve şekil değil, Abstract ve Conclusion içindeki sayılar da aynı kayıt zincirinden gelmelidir.

## 4. “Her sonucu üreten kod” için üretim sözleşmesi

Önerilen akış:

```text
Veri + manifest + yapılandırma + seed listesi
                     |
                     v
          Deney koşuları ve atamalar
                     |
                     v
      Bağımsız validator ve bileşen puanları
                     |
                     v
           Dondurulmuş sonuç kayıtları
                     |
                     v
      Özet tablolar + şekiller + iddia kaydı
                     |
                     v
           Makale + grafik özet
```

İki yeniden üretim modu tasarlanmalı:

1. **Sonuçları yeniden hesaplama:** Gerçek girdilerden deneyleri, validator'ı ve raporları çalıştırır. Zorunlu kod kapsamı bu yolu içerir; yalnız hazır CSV'den grafik çizmek yeterli değildir.
2. **Raporları yeniden üretme:** Dondurulmuş sonuçlardan bütün makale tablolarını/şekillerini yeniden üretir. Hızlı denetim içindir; deney kodunun yerine geçmez.

Gelecekte önerilen komut arayüzleri `run_experiments`, `validate_results`, `build_paper_assets` olabilir. Bunlar mevcut komutlar değildir; isimler uygulama planında kesinleşir. Kısa demo/smoke modu bütün makale deneylerini üretmiş gibi sunulmaz.

### Sonuç ve iddia kaydı

| Alan | Anlam |
|---|---|
| `asset_id` / `claim_id` | T1, T2, F1 veya metindeki belirli sayısal iddia |
| `input_hashes`, `profile`, `config_hash` | Hangi veri, model ve ağırlıklar kullanıldı? |
| `run_ids`, `seed_list`, `status_filter` | Hangi koşular toplandı; hata/timeout dahil etme politikası ne? |
| `aggregation` | Ortalama/medyan, fizibilite paydası, yuvarlama, güven aralığı varsa yöntemi |
| `generator`, `output_path`, `output_hash` | Hangi kod varlığı üretiyor; nihai dosya hangisi? |
| `paper_location` | Hangi bölüm/şekil/tablo/özet cümlesinde kullanılıyor? |

Önerilen iyileşme yüzdesi, **küçük değeri iyi olan aynı amaç** ve aynı instance için $100(f_{base}-f_{method})/f_{base}$ olabilir. $f_{base}=0$ ise yüzde tanımsızdır; mutlak fark ver. Baseline fizibil değilse soft maliyet iyileşmesi hesaplama. Normalizasyon/amaç değişmişse aynı yüzdeye dahil etme. Nihai grafik özette de aynı tanım geçer.

Rastgelelik için seed, algoritma ayarları, sürümler ve iş parçacığı sayısı kaydedilir. Yeniden koşmada wall-clock sürenin veya çok iş parçacıklı aramanın bit düzeyinde aynı çıkması vaat edilmez. Bilimsel tekrar ölçütleri ve sayısal toleranslar deneyden önce tanımlanır; kaydedilmiş sonuçlardan rapor üretimi daha sıkı dosya/yuvarlama kontrolleriyle doğrulanabilir.

### Önerilen teslim paketi

```text
paper/                 Makale kaynağı, kaynakça ve nihai PDF
src/                   Veri, model, yöntem ve validator uygulaması
tests/                 Anlamlı küçük örnekler ve regresyon kontrolleri
configs/               Bütün makale koşularının ayarları
data/                  Paylaşılabilir örnekler ve veri erişim manifesti
results/               Ham koşu kayıtları ve doğrulama raporları
artifacts/             Koddan üretilen makale tabloları ve şekiller
graphical-abstract/    Düzenlenebilir kaynak ve nihai görsel
README                 Kurulum, tam deney/rapor komutları, süre ve veri erişimi
environment lock      Python/kütüphane/solver sürümlerinin sabit kaydı
```

Bu bir gelecek kod deposu tasarımıdır; klasörler şu anda oluşturulmadı ve mevcut wiki mimarisine uygulanmış sayılmaz. GitHub yalnız barındırma seçeneğidir; ZIP veya başka bir teslim yöntemi kullanılsa da aynı kod kapsamı gerekir.

**Gerçek veri kısıtı:** Halka açık paylaşım izni yoksa özel değerlendirme erişimi, kurum içi çalıştırma veya başka yetkili çözüm öğretim elemanıyla netleştirilir. Sentetik demo dış okuyucuya yardımcı olur; gerçek veri üzerinde makalede verilen sonuçları üretme şartını kendiliğinden karşılamaz. Bu erişim düzeni nihai teslimden önce çözülmeli; yalnız kodun varlığı yeterli sayılmamalıdır.

## 5. Grafik özet brifi

Önerilen tek yatay akışta dört panel:

| Panel | Gösterilecek içerik | Kaçınılacak hata |
|---|---|---|
| Girdi | Çatışma grafiği, derslik kapasiteleri, takvim | Gerçek öğrenci isimleri veya tanınabilir kayıtlar |
| Yöntem | Greedy başlangıç + MILP/SA; seçilen yöntem akışı | Uygulanmayan algoritmaları çalışmış gibi göstermek |
| Çıktı | Anonim sınav kodlarıyla küçük, doğrulanmış oda–periyot kesiti | Süslü ama fizibil olmayan takvim |
| Ana bulgu | F1/F2/T2'den türetilen bir ölçüm; gerekiyorsa sınırlama | Henüz ölçülmemiş “%X iyileşme”, hayali 0-gap veya genellenmiş başarı |

İçerik tasarımında tutarlı renkler kullan: model, yöntem, çıktı ve kanıt birbirinden ayırt edilsin; renksiz görüntüde de etiketler okunabilsin. SVG veya PDF gibi düzenlenebilir/vektörel kaynak ve okunabilir raster dışa aktarım bir **öneridir**. Ders yönergesi belirli piksel ölçüsü, DPI veya dosya türü vermedi; başka IEEE dergilerinin grafik özet kuralları bu derse zorunlu olarak taşınmaz.

Sonuçlar yokken üretilecek eskiz yalnız “taslak” işaretli olur; nihai görselde yer tutucu sayı bulunmaz. Nicel panel, makale tablolarının kullandığı sonuç dosyalarından üretilmeli; elle ayrı sayı yazılmamalı.

## 6. Teslim öncesi kontrol listesi

- [ ] PDF IEEE biçiminde; başlık ve kaynakça dahil seçilen toplam sayfa politikasıyla en fazla 10 sayfa.
- [ ] Benimsenen önerilen yapıda Abstract 150–250 kelime, Index Terms, I–VII ve References mevcut.
- [ ] Model, yöntem, uygulama ve eleştirel değerlendirme için [yetkinlik kanıtları](project-requirements.md) görünür.
- [ ] Her sayısal iddia/şekil/tablo bir sonuç ve üretim komutuna bağlı; elle sonuç düzenleme yok.
- [ ] Bütün deneyleri üretme ve hazır sonuçtan rapor üretme yolları ayrı ayrı çalıştırıldı.
- [ ] Gerçek veri erişimi değerlendiricinin sonuçları üretmesine izin verecek biçimde çözüldü.
- [ ] Timeout/başarısızlıklar ve optimalite toleransları raporda saklanmadı.
- [ ] Grafik özet nihai makaleyle aynı model, yöntem ve sayısal sonucu gösteriyor.
- [ ] Sınırlamalar ve AI desteğinin somut kullanımı beyan edildi.

Bu liste henüz tamamlanmadı; wiki bakımı sırasında işaretlenmez. İşaretler ancak gerçek teslimler üretildikten ve ilgili komutlar çalıştırıldıktan sonra güncellenir.

## Cross-Links

- [Gereksinimler ve yönergenin aslı](project-requirements.md)
- [Proje rehberi](exam-timetabling-project.md)
- [Matematiksel model](mathematical-model.md)
- [Algoritmalar ve doğrulama](algorithms-and-validation.md)
- [Veri sözleşmesi](data-and-benchmarks.md)
- [Deney protokolü](experimental-protocol.md)
- [Araştırma fikirleri](research-ideas-and-decisions.md)

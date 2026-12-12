---
title: Sınav yer–tarih–saat optimizasyonu proje rehberi
category: project
sources:
  - wiki/project/project-requirements.md
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf
  - https://people.cs.nott.ac.uk/pszrq/data.htm
  - https://muller.unitime.org/itc2007.pdf
updated: 2026-12-10
tags: [term-project, exam-timetabling, milp, simulated-annealing, roadmap]
---

# Sınav yer–tarih–saat optimizasyonu

> **Hedef:** Gerçek öğrenci kayıtları, derslikler ve takvim üzerinden çakışmasız, kapasiteye uygun ve öğrenci yükünü gözeten sınav çizelgesi üretmek; yöntemleri aynı koşullarda değerlendirmek.
> **Durum:** Araştırma ve tasarım belgeleri; solver veya deney sonuçları henüz yok. Kullanıcı gerçek veri bulunduğunu bildirdi; veri içeriği bu oturumda incelenmedi.

## 1. Buradan başlayın

| İhtiyaç | Okunacak sayfa | Elde edeceğiniz çıktı |
|---|---|---|
| Teslim şartlarını ve yetkinlikleri kontrol etmek | [Gereksinim matrisi](project-requirements.md) | Üç zorunlu teslim, dört yetkinlik; öneri/isteğe bağlı ayrımı |
| Makale, kod ve grafik özeti hazırlamak | [Makale ve teslim planı](paper-and-delivery-plan.md) | 10 sayfa bütçesi, sonuçların üretim zinciri ve grafik özet brifi |
| Kurum verisini hazırlamak | [Veri sözleşmesi ve benchmark](data-and-benchmarks.md) | Kimlik, kapasite, süre, müsaitlik ve kaynak manifesti |
| Modeli yazmak | [Matematiksel model](mathematical-model.md) | Açık kapsam, hard/soft ayrımı, doğru doğrusal amaç |
| Algoritma geliştirmek | [Algoritmalar ve validator](algorithms-and-validation.md) | Greedy–MILP–SA tasarımı ve test öncelikleri |
| Sonucu bilimsel değerlendirmek | [Deney protokolü](experimental-protocol.md) | Bütçe, seed, bound, fizibilite ve sonuç kaydı |
| İlgili çalışmaları kurmak | [Literatür haritası](similar-problems-and-literature.md) | Doğrulanmış kaynaklar ve karşılaştırma sınırları |
| Katkıyı farklılaştırmak | [Fikirler ve açık kararlar](research-ideas-and-decisions.md) | Onarım, adalet, dayanıklılık hipotezleri |
| LP bilgisini MILP'e bağlamak | [Tamsayılı programlama ve alt sınırlar](../concepts/integer-programming-and-bounds.md) | Gevşetme, branch-and-bound, clique güçlendirmesi |
| Nelerin düzeltildiğini görmek | [Wiki denetimi](wiki-audit.md) | Hatalar, kanıtlar, kalan açık noktalar |

## 2. Önce fizibilite, sonra kalite

Her sınav tek bir uygun periyotta yapılmalı; ortak öğrencili sınavlar ve sabit ortak personel çakışmamalı; yeterli sınav kapasitesi ayrılmalı; derslik ve müsaitlik kuralları korunmalı. Stres, boş koltuk ve geç saat gibi tercihler bu fizibil küme üzerinde optimize edilir.

Önerilen ilk kurum modeli: **tek periyot içinde biten sınav; sınav birden fazla dersliğe bölünebilir; aynı derslikte aynı anda yalnız bir sınav**. Bunlar kurumdan teyit edilecek varsayımlardır. Carter ve ITC modellerinin kuralları farklıdır; kurumsal sonuç doğrudan bu benchmark skorlarıyla kıyaslanmaz. Oda paylaşımı ayrımı için [Müller §2.1](https://muller.unitime.org/itc2007.pdf), Carter kapsamı için [Nottingham veri kataloğu](https://people.cs.nott.ac.uk/pszrq/data.htm).

Ayrıntılı formülasyon yalnız [model sayfasında](mathematical-model.md) tutulur. Böylece ana rehber ve uygulama notları farklı formüller taşımaz.

## 3. En küçük güçlü çalışma

1. Gerçek veriyi sözleşmeye eşleştir; varsayımları ve kaynağını kaydet.
2. Bağımsız fizibilite ve puan hesabını küçük, elle çözülebilir örneklerle doğrula.
3. Greedy ile başlangıç; MILP ile küçük örneklerde optimum ve alt sınır; SA ile büyük örneklerde iyileştirme.
4. Aynı amaç, veri, zaman ve donanım koşullarında karşılaştır; başarısız koşuları da raporla.
5. Bir ana genişletme seç: tercihen **az değişiklikle yeniden çizelgeleme** veya **öğrenci adaleti**.

Bu tasarım yeni bir algoritma icadı iddiası taşımaz. Güçlü tarafı doğru kurum modeli, güvenilir ölçüm ve veriye dayalı ödünleşim analizidir. Üstünlük ve ölçeklenebilirlik deneyler tamamlanınca değerlendirilebilir.

## 4. Dersle bağlantı ve kaynak sınırı

| Ders kaynağı | Projeye katkı | Kanıt durumu |
|---|---|---|
| Week 01, Slayt 17 ve 19 | Altı adımda modelleme; ikili atama ve kapasite | [Yerel slayt](../../docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf) doğrulandı |
| Week 02 | Konvekslik ve sayısal doğruluk | [Konvekslik](../concepts/calculus-curvature-and-convexity.md) ve [sayısal gerçeklik](../concepts/numerical-reality.md) |
| Week 03 | LP geometrisi ve Simplex | [Kavram sayfası](../concepts/linear-programming-and-simplex.md) |
| Week 04, Slayt 14 ve 16 | Tamsayılı gölge fiyatı uyarısı; modelleme/solver ayrımı | [Yerel slayt](../../docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf) doğrulandı |
| Week 12 ve 14 | Tamsayılı programlama ve metaheuristic teorisi | Müfredatta var; slaytları **henüz depoda yok** |

## 5. Doğrulanmış teslimler ve yetkinlikler

[Müfredat, PDF s. 1–2](../../docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf) projenin notun %30'u olduğunu, 15. haftada 15 dakika sunum + canlı demo bulunduğunu ve AI kullanımının raporda açıklanmasını doğrular.

Kullanıcının 2026-12-10 tarihinde paylaştığı [proje yönergesi](project-requirements.md) üç teslimi açıkça doğruluyor:

1. **IEEE biçiminde, en fazla 10 sayfalık araştırma makalesi.**
2. **Makaledeki her sonucu üreten kod.** Bu kapsam yalnız solver'ı değil sayısal özet, tablo ve şekillerin üretimini de kapsar.
3. **Grafik özet.** Nihai problem–yöntem–çıktı–bulgu ilişkisini gösterir.

GitHub kullanımı **isteğe bağlıdır**; kod teslimi zorunludur. Yönergenin bölüm sıralaması ve 150–250 kelimelik Abstract + Index Terms yapısı önerilir; çalışma planı bu yapıyı benimser. Dört yetkinlik açıkça gösterilmeli: **modellemek, yapıya uygun yöntem seçmek, uygulamak ve sonucu eleştirel değerlendirmek**. [Gereksinim matrisi](project-requirements.md) her birinin kanıtını, [teslim planı](paper-and-delivery-plan.md) üretilecek dosyaları ve kontrol ölçütlerini eşler.

Sınav problemi, dersin Week 01 ikili kaynak atama örneğine benzer bir ayrık çizelgeleme uygulamasıdır; bilgisayar mühendisliği katkısı modelin yanında veri işleme, algoritma uygulaması, bağımsız doğrulama ve yeniden üretilebilir hesaplama akışında görünür olmalıdır.

## 6. Önerilen rapor iskeleti

Aşağıdaki kısa iskelet, yönergedeki Abstract/Index Terms ve I–VII/References önerisine karşılık gelir. Ayrıntılı [sayfa bütçesi ve bölüm kanıtları](paper-and-delivery-plan.md) toplam 10 sayfa sınırını gözetir.

| Bölüm | İçerik | Wikideki dayanak |
|---|---|---|
| Giriş | Kurumsal sorun, kapsam ve araştırma soruları | Bu rehber, fikirler |
| İlgili çalışmalar | Doğru problem ailesi ve benchmark | Literatür |
| Model | Kümeler, kararlar, hard constraints, amaç | Matematiksel model |
| Yöntem | Greedy, MILP, SA, başlangıç ve oda onarımı | Algoritmalar |
| Deney tasarımı | Veri, sürümler, bütçe, seed, ölçütler | Veri ve deney protokolü |
| Sonuçlar | Gerçek çıktıdan tablolar; başarısızlık ve bound'lar | Deney protokolü |
| Sınırlamalar | Veri kapsamı, süre, gözetmen/oda politikası | Model ve açık kararlar |
| Kaynaklar ve AI beyanı | Hangi araç hangi işte kullanıldı? | Literatür ve denetim |

**Başlık önerisi:** “Gerçek Kurum Verisiyle Sınav Çizelgeleme ve Derslik Ataması: MILP ve Benzetimli Tavlamanın Karşılaştırılması.” Genişletme seçilirse başlık kapsamı yansıtacak şekilde yenilenir.

## Cross-Links

- [Doğrulanmış gereksinimler](project-requirements.md)
- [Makale, kod ve grafik özet teslim planı](paper-and-delivery-plan.md)

- [Matematiksel model](mathematical-model.md)
- [Veri sözleşmesi](data-and-benchmarks.md) · [Akdeniz CSE sınav kataloğu (30 ders, 12 sınıf)](akdeniz-exam-catalog.md)
- [Algoritmalar ve doğrulama](algorithms-and-validation.md)
- [Deney protokolü](experimental-protocol.md)
- [Literatür](similar-problems-and-literature.md)
- [Yeni fikirler ve kararlar](research-ideas-and-decisions.md) · [Ek araştırma fikirleri](research-ideas.md)
- **Teknik derinleştirme sayfaları:** [Formülasyon derinleştirme](formulation-deep-dive.md) · [Çözücüler ve araçlar](solvers-and-tooling.md) · [Metaheuristikler & LNS](heuristics-and-metaheuristics.md) · [Benchmarklar (Toronto/ITC/Yeditepe)](benchmarks-and-datasets.md) · [İstatistik ve TDD metodolojisi](experiment-methodology.md) · [Genişletilmiş kaynakça](references.md)
- [Wiki denetimi](wiki-audit.md)
- [Ders genel görünümü](../course-overview.md)
- [Ana katalog](../../index.md)

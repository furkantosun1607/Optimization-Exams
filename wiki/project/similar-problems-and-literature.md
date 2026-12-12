---
title: Doğrulanmış literatür ve benzer problem haritası
category: project
sources:
  - https://doi.org/10.1057/jors.1996.37
  - https://people.cs.nott.ac.uk/pszrq/data.htm
  - https://doi.org/10.1007/s10951-008-0077-5
  - https://www.eeecs.qub.ac.uk/itc2007/examtrack/report/Exam_Track_TechReportv4.0.pdf
  - https://muller.unitime.org/itc2007.pdf
  - https://doi.org/10.1109/ACCESS.2024.3378054
  - https://doi.org/10.1016/j.asoc.2017.01.026
  - https://doi.org/10.1007/s10951-024-00815-y
updated: 2026-12-10
tags: [literature, related-work, carter, itc-2007, fairness, robustness]
---

# Literatür ve benzer problemler

> **Araştırma tarihi:** 2026-12-10. Odaklı bir kaynak taramasıdır; sistematik veya eksiksiz literatür taraması değildir. Temel benchmark, yöntem aileleri, adalet ve dayanıklılık kaynakları incelendi. Arama motorunun tarama/yükleme tarihi yayın yılı yerine kullanılmadı.

## 1. Aynı ad altında farklı problemler

| Problem | Bizim projeyle ilişkisi | Karşılaştırma sınırı |
|---|---|---|
| Carter/Toronto UETP | Öğrenci çatışması ve periyot yakınlığı | Özgün model odasız; veri sürümü, periyot sayısı ve normalize puan eşleşmeli |
| ITC-2007 Track 1 | Kapasite, süre, takvim ve kurumsal tercihler | Paylaşımlı oda, tek oda/sınav ve resmi ek kurallar; split/exclusive profilimizle özdeş değil |
| Üniversite ders çizelgeleme | Kaynak ve zaman ataması | Haftalık tekrar, müfredat/şube kuralları farklı; ITC ders track'leri sınav benchmark'ı değildir |
| Grafik boyama | Ortak öğrenci/personel kenarlarını ayrı periyotlara koymak | Oda ve zaman uygunluğu yoksa özel durum; kurum modelinin tamamı değil |
| Kapasiteli atama/paketleme | Periyottaki sınavlara derslik ayırmak | Oda paylaşımı ve sınav bölünmesi seçimine göre alt problem değişir |
| Gözetmen çizelgeleme | Personel yükü ve görev uygunluğu | Ayrı/bütünleşik alt problem; öğretim elemanı çatışması bunu çözmez |

Carter veri sürümleri [Nottingham kataloğunda](https://people.cs.nott.ac.uk/pszrq/data.htm), ITC kapsamı [Müller §2.1'de](https://muller.unitime.org/itc2007.pdf) açıklanır. ITC'nin resmi cezası Carter'ın üstel yakınlık cezasıyla aynı değildir; “ITC/Carter cezası” ortak adı kullanılmamalı. Gün sınırı için [resmi değerlendirme tanımı](https://www.eeecs.qub.ac.uk/itc2007/examtrack/exam_track_index_files/examevaluation.htm).

## 2. Kaynak kayıtları ve projede kullanımı

| Kimlik | Doğrulanmış bibliyografik kayıt | Kullanım | Erişim/kapsam |
|---|---|---|---|
| R1 | M. W. Carter, G. Laporte, S. Y. Lee, “Examination Timetabling: Algorithmic Strategies and Applications,” *JORS*, 47(3), 373–383, **1996**. [DOI](https://doi.org/10.1057/jors.1996.37) | Temel problem ve yapıcı yöntemlerin tarihsel bağlamı | Yayıncı metadata/özeti; bütün sayısal sonuçlar yeniden incelenmedi |
| R2 | R. Qu, E. K. Burke, B. McCollum, L. T. G. Merlot, S. Y. Lee, “A Survey of Search Methodologies and Automated System Development for Examination Timetabling,” *Journal of Scheduling*, 12(1), 55–89, **2009**. [DOI](https://doi.org/10.1007/s10951-008-0077-5), [yazar PDF'i](https://people.cs.nott.ac.uk/pszrq/files/Exam_Review.pdf) | Yöntem aileleri ve benchmark sürümleri | Özet ve benchmark bölümü incelendi; yazar PDF'i dergi sayfalarıyla birebir eşleşmeyebilir |
| R3 | B. McCollum, P. McMullan, E. K. Burke, A. J. Parkes, R. Qu, “The Second International Timetabling Competition: Examination Timetabling Track,” teknik rapor v4.0, **20 Eylül 2007**. [Rapor](https://www.eeecs.qub.ac.uk/itc2007/examtrack/report/Exam_Track_TechReportv4.0.pdf) | Resmi modelin birincil kaynağı | Arama dizininden künye/özet doğrulandı; doğrudan erişim başarısız. Ayrıntılar resmi HTML ve R4 ile çapraz kontrol edildi |
| R4 | T. Müller, “ITC2007 Solver Description: A Hybrid Approach.” [Yazar PDF'i](https://muller.unitime.org/itc2007.pdf) | Track 1, oda paylaşımı ve hibrit arama örneği | §2.1 incelendi. Dergi cildi/sayfaları doğrulanmadığından eklenmedi |
| R5 | E. S. K. Siew, S.-N. Sze, S. L. Goh, G. Kendall, N. R. Sabar, S. Abdullah, “A Survey of Solution Methodologies for Exam Timetabling Problems,” *IEEE Access*, 12, 41479–41498, **2024**. [DOI](https://doi.org/10.1109/ACCESS.2024.3378054), [yazar PDF'i](https://www.graham-kendall.com/papers/siewetal2024a.pdf) | 2012–2023 yöntembilim haritası | Özet/problem sınıflandırması; “2026'nın en iyi yöntemi” kanıtı değildir |
| R6 | A. Muklason, A. J. Parkes, E. Özcan, B. McCollum, P. McMullan, “Fairness in examination timetabling: Student preferences and extended formulations,” *Applied Soft Computing*, 55, 302–318, **2017**. [DOI](https://doi.org/10.1016/j.asoc.2017.01.026), [yayıncı](https://www.sciencedirect.com/science/article/pii/S1568494617300418) | Öğrenci tercihleri ve adalet | Yayıncı özet/önizleme; sayısal sonuçlar projeye aktarılmadı |
| R7 | B. Bassimir, R. Wanka, “On the computation of robust examination timetables: methods and experimental results,” *Journal of Scheduling*, 28, 159–181, **2025**; çevrimiçi **7 Kasım 2024**. [Açık makale/DOI](https://link.springer.com/article/10.1007/s10951-024-00815-y) | Belirsiz kayıtlar ve dayanıklılık | Özet/giriş ve künye; basit tampon modelimizle özdeş değildir |

**Tarih örneği:** R1'in yayıncı sitesindeki 2017 çevrimiçi yükleme tarihi, makalenin 1996 dergi yılını değiştirmez. R7'de çevrimiçi yıl ve cilt yılı birlikte belirtilir. DOI doğrulanmadan benzer başlıklı yayına cilt/sayfa eklenmez.

## 3. Çıkarılabilen ve çıkarılamayan sonuçlar

**Desteklenen çerçeve:** Problem kuralları ve benchmark profilleri farklılaşır. Grafik tabanlı başlangıç, matematiksel optimizasyon, yerel arama, metaheuristic ve hibrit yöntemler yerleşik ailelerdir. Ortalama ceza azalırken bireysel yük eşitlenmeyebilir. Kayıt belirsizliği yeniden onarım gerektirebilir. Dayanaklar sırasıyla R2/R5, R6 ve R7'dir.

**Bu taramanın göstermediği iddialar:** “Çoğu çalışma yalnız MILP veya yalnız SA kullanır”, “SA her benchmark'ta en iyi yöntemdir”, “MILP küçük örnekleri kesin 60 saniyede çözer”, “adil çizelge notları yükseltir”, “bizim hibritimiz literatürde ilk.” Önceki wikideki desteklenmeyen üstünlük/yenilik genellemeleri kaldırıldı. Böyle iddialar için tam problem/amaç eşleşmesi ve yeni deneyler gerekir.

## 4. İlgili çalışmalar bölümünü kurmak

1. **Problem:** Carter'ın periyot ataması ile gerçek oda kısıtlarını ayır; R1/R2 ve veri kataloğu.
2. **Kurum farkı:** Sınav bölme, oda paylaşımı, süre ve takvimi resmi ITC ile karşılaştır; R3/R4.
3. **Yöntem seçimi:** MILP'in sınır/kanıt bilgisi ile yerel aramanın esnekliğini açıkla; R2/R5. Genel aile ile özel algoritmayı ayır.
4. **Tek genişletme:** Adalet için R6; dayanıklılık için R7; az değişiklikli onarım için UniTime dokümantasyonu ve hedefli ek tarama.
5. **Katkı:** Kuruma özgü açık model, bağımsız validator, eşit bütçeli deney ve genişletmenin ablation'ı. Deney yokken sonuç dili kullanma.

## 5. Daha uzak benzerlikler: analoji, özdeşlik değil

| Alan | Aktarılabilir fikir | Fark |
|---|---|---|
| Register allocation | Çatışma grafiği ve boyama | Spill/yeniden yazma sınavda doğrudan karşılık bulmaz |
| Frekans atama | Kaynak uzaklığı cezası | Frekans uzaklığı tarih/dinlenme süresi değildir |
| VM yerleştirme | Kapasite ve anti-affinity | Bölünebilirlik ve zaman farklıdır |
| Havaalanı kapısı / ameliyathane | Zaman aralığı, kaynak, tampon | Örtüşme ve operasyon ayrı model ister |
| Hemşire/gözetmen ataması | Dinlenme ve yük dengesi | Kişi niteliği ve vardiya kuralları burada modellenmedi |

Bu satırlar araştırma yönlendirmesidir; bu alanların makale künyesi yerine geçmez. Yöntem aktarılacaksa ilgili birincil kaynak ayrıca doğrulanmalıdır.

## 6. Sonraki hedefli tarama

Genişletme seçilince şu soruyla daraltın: “Aynı room-splitting/exclusivity kuralı ve aynı yeniden çizelgeleme maliyetiyle hangi yöntem var?” veya “Öğrenci başına minimax cezası ve ortalama Carter maliyeti birlikte nerede incelenmiş?” Her aday için problem, amaç, veri sürümü, bütçe, kod/validator erişimi ve sınırlamaları kaydedin. Yeni araştırma tarihini `updated` ve `log.md` içinde tutun.

## Cross-Links

- [Proje rehberi](exam-timetabling-project.md)
- [Veri ve benchmark profilleri](data-and-benchmarks.md)
- [Matematiksel model](mathematical-model.md)
- [Araştırma fikirleri](research-ideas-and-decisions.md)
- [Deney protokolü](experimental-protocol.md)
- [Wiki denetimi](wiki-audit.md)

---
title: Wiki denetimi — bulgular, düzeltmeler ve kaynak sınırları
category: project
sources:
  - wiki/project/project-requirements.md
  - AGENTS.md
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf
  - https://people.cs.nott.ac.uk/pszrq/data.htm
  - https://muller.unitime.org/itc2007.pdf
updated: 2026-12-10
tags: [wiki-audit, lint, corrections, provenance, quality]
---

# Wiki denetimi — 10 Aralık 2026

> **Güncel gereksinim bilgisi:** İlk denetimden sonra kullanıcı proje yönergesini paylaştı. **IEEE biçimi, en fazla 10 sayfa, makaledeki her sonucu üreten kod ve grafik özet artık bu kaynakla doğrulanmıştır. GitHub isteğe bağlıdır.** Aşağıdaki ilk tur bulguları o sırada mevcut kanıtı anlatır; güncel teslim şartları [gereksinimler sayfasındadır](project-requirements.md). Sonraki uyum çalışması bu sayfanın 6. bölümünde kayıtlıdır.

## 1. İnceleme kapsamı

Başlangıçtaki 11 wiki sayfası okundu; katalog, kaynak envanteri, YAML alanları ve yerel bağlantılar incelendi. `docs/` altında 7 PDF, 2 notebook ve 2 DOCX olmak üzere 11 ham dosya var. Ham kaynaklar yeniden ingest edilmedi; projenin kritik ders/politika atıfları için müfredatın iki sayfası, Week 01 Slayt 17/19 ve Week 04 Slayt 14/16 yeniden okundu. Diğer derslerin bütün slaytları veya notebook çıktıları baştan sona yeniden doğrulanmadı.

Başlangıçta yerel bağlantı veya zorunlu metadata hatası bulunmadı; asıl açıklar matematiksel doğruluk, kanıt düzeyi ve projenin uygulanabilirliğiydi. İçerik genişletmesi 8 yeni sayfa ile toplam 19 wiki sayfasını hedefler. Kullanıcı gerçek kurum verisinin mevcut olduğunu bildirdi; dosyalar bu oturumda incelenmedi.

## 2. Önemli bulgular ve yapılan düzeltmeler

| Bulgu | Neden önemli? | Düzeltilmiş başvuru |
|---|---|---|
| Carter ve ITC-2007 cezası aynı gösterilmişti | Farklı amaçlarla bilimsel karşılaştırma yapılamaz | [Veri profilleri](data-and-benchmarks.md), [literatür](similar-problems-and-literature.md) |
| ITC, kurum modelinin tam karşılığı sayılmıştı | Oda paylaşımı ve sınavın odalara bölünmesi kuralları farklı | [Model kapsamı](mathematical-model.md) |
| Yakınlık doğrusal gösteriminde yalnız bir zaman sırası vardı | Önce/sonra sırası ters dönünce gerçek ceza kaçabiliyordu | [İki yönlü gösterim](mathematical-model.md) |
| Bölünmüş sınavda boş koltuk formülü yanlıştı | 100 öğrenci, iki 60 kişilik odada 20 boş koltuk yerine sıfır bulunuyordu | [Kapasite ve amaç](mathematical-model.md) |
| Süre “slot” diye tanımlanmış ama işgal modellenmemişti | Uzun sınavlar kâğıt üzerinde fizibil görünebilirdi | Tek periyotta bitme varsayımı; [model](mathematical-model.md) |
| Kempe hamlesi tüm fizibiliteyi korur gibi anlatılmıştı | Oda, müsaitlik ve sabit atamalar bozulabilir | [Algoritma ve oda onarımı](algorithms-and-validation.md) |
| OR-Tools, CP-SAT ve MILP araç rolleri karışmıştı | API, tamsayı alanı ve bound yorumları farklı | [Algoritmalar](algorithms-and-validation.md), labs özeti |
| “Provable optimality” sanki küçük ölçekte garantiymiş gibi sunulmuştu | Zaman aşımı/çözüm yok/kanıtlı infeasible ayrılmalı | [Deney protokolü](experimental-protocol.md) |
| İlk turda IEEE/10 sayfa/grafik özet kaynağı yoktu | Sonradan paylaşılan yönerge bu üç gereksinimi ve tüm sonuçları üreten kodu doğruladı; GitHub isteğe bağlı | [Yeni gereksinim kaynağı](project-requirements.md); müfredatla karıştırılmadı |
| Literatür atıfları izlenebilir değildi, yenilik/üstünlük genellenmişti | İlgili çalışmalar ve katkı iddiası savunulamazdı | DOI, erişim düzeyi ve tarih içeren [kaynak kayıtları](similar-problems-and-literature.md) |
| Genel matris için eigenvalue oranı koşul sayısı denmişti | Genel 2-norm formülü tekil değer oranıdır; SPD'de özdeğer oranı kullanılabilir | [Numerical Reality](../concepts/numerical-reality.md) |
| PSD, katı konvekslik ve LP optimumuna dair koşullar eksikti | Özel durumlar genel teorem sanılabilirdi | [Konvekslik](../concepts/calculus-curvature-and-convexity.md), [LP](../concepts/linear-programming-and-simplex.md) |
| Durağan noktada gradient-check paydası sıfır olabiliyordu | Tanısal örnek `NaN` verebilirdi | [Labs özeti](../labs-and-exam/labs-summary.md) |

Ders kavramlarında ayrıca başlangıç Simplex bazının fizibilite koşulu, sıfır reduced cost'un dejenerasyon durumu, Newton'un yerel adımı, BFGS secant eşitliği ve complex-step yönteminin analitiklik koşulu açıklaştırıldı. Bunlar matematiksel açıklamalardır; slaytların kelimesi kelimesine alıntısı değildir.

Bağımsız incelemenin bulguları da düzeltildi: Markdown tablolarındaki cardinality çizgileri, yöntemlerin aynı instance üzerinde eşlenmesi, yalnız oda değişiminin zaman değişiminden ayrılması, Week 15 için kaynaksız teslim tarihi, PD/PSD minor testinin farkı, indirgemede izole düğümlerin pozitif katılımı ve takma kimliklendirme terminolojisi. Bunların tamamı doğruluk/uygulanabilirlik için ele alındı; ertelenen inceleme bulgusu yok.

## 3. Yeni bilginin nereden geldiği

- **Yerel ders kanıtı:** Modelleme ve araç ayrımı için belirtilen slaytlar; not ağırlığı/sunum/AI politikası için müfredat.
- **Dış kaynak:** Benchmark kuralları, DOI'li literatür, HiGHS/SciPy/CP-SAT dokümantasyonu. Araştırma tarihi 2026-12-10. Erişilemeyen resmi rapor açıkça [literatürde](similar-problems-and-literature.md) işaretli; onun yerine doğrulanmamış sayfa ayrıntısı yazılmadı.
- **Kendi sentezimiz:** Kurum MILP modeli, veri sözleşmesi, validator mimarisi, deney planı ve uygulama sırası.
- **Hipotez/öneri:** Onarım, minimax öğrenci adaleti, yerel MILP ve tampon senaryoları. Ölçülmüş sonuç gibi sunulmadı.

Week 07–14 ham slaytları hâlâ yok. Yeni tamsayılı programlama sayfası **ek proje köprüsüdür**, eksik Week 12'nin ingest edilmiş özeti değildir.

## 4. Kabul kontrolleri

Son içerik üzerinde geçici Python QA çalıştırması ve bağımsız içerik incelemesi yapıldı. Kayıt, 2026-12-10 tarihli bu çalışma içindir:

| Kontrol | Sonuç |
|---|---|
| Katalog ve tüm wiki yerel bağlantıları | 19 wiki sayfası + katalog; 201 bağlantı kontrol edildi, 0 kırık bağlantı |
| YAML alanları ve Cross-Links | 19/19 sayfa geçerli; tarih, kaynak listesi ve etiket türleri kontrol edildi |
| Katalog dışı/orphan sayfalar | 0; bütün wiki sayfaları `index.md` içinde listeli |
| Markdown tabloları, kod ve display-math blokları | Hücre sayıları ve blok denklikleri geçerli; Türkçe karakter kaybı taraması temiz |
| Yakınlık doğrusal gösterimi | 56 sıralı zaman atamasında doğru; eski tek yönlü gösterim için 25 karşı örnek |
| Öğrenci puanı = çatışma-ağırlıklı toplam | 120 küçük fizibil atamada eşitlik doğrulandı |
| Bölünmüş oda ve LP/IP örneği | Boş koltuk 20; SciPy/HiGHS ile oda sayısı LP alt sınırı 5/3, IP optimumu 2 |
| Ek matematik kontrolleri | Clique/PSD karşı örnekleri, 64 grafik indirgeme inşası, oda–zaman değişimi ayrımı ve gradient-check örnekleri geçti |
| 11 ham dosyanın önce/sonra SHA-256 karşılaştırması | 11/11 birebir aynı; ekleme/silme yok |
| Bağımsız içerik incelemesi | Tamamlandı; önemli ve doğrulukla ilgili küçük bulgular giderildi, ertelenen bulgu yok |

Bu kontroller Markdown'ın bütün editörlerde aynı render edildiğini, bütün dış bağlantıların sürekli erişilebilir olduğunu veya gelecek solver'ın çalıştığını kanıtlamaz. İçerik incelemesi odaklıdır; bütün kurs formüllerinin biçimsel ispat denetimi yapılmadı.

## 5. Kalan kararlar

Gerçek dosya şeması, bölünme/paylaşım politikası, gözetmen gereksinimi, periyot dışına taşan sınavlar ve veri paylaşım yetkisi netleşmeli. Teslimlerin kendisi artık [paylaşılan yönergeyle](project-requirements.md) belli; yalnız son tarih, özel şablon ve grafik dosya ölçüsü/türü belirtilmedi. Kurum solver'ı uygulanmadan önce [karar tablosu](research-ideas-and-decisions.md) doldurulmalıdır.

AI desteğiyle bu oturumda wiki denetimi, kaynak taraması, model düzeltmesi ve belge yazımı yapıldı. Bu içerikler rapora/koda aktarılırsa ders politikasına uygun AI beyanına dahil edilmelidir.

## 6. Yeni yönerge sonrası uyum çalışması

**Yeni kaynak:** Kullanıcının aynı gün paylaştığı metin [gereksinimler sayfasında](project-requirements.md) korunur; `docs/` altındaki 11 dosya değiştirilmedi. Bir sohbet kaynağı PDF ingest'i gibi gösterilmez. Eski `log.md` kayıtları tarihsel kanıt durumunu korur; yeni bilgi append-only kayıtla eklenir.

**Eklenen destek:** [Makale ve teslim planı](paper-and-delivery-plan.md), 9,5 sayfa içerik + 0,5 sayfa rezerv; dört yetkinlik kanıtı; makaledeki her sayının deney/rapor koduna bağlanması; gerçek veri erişimi ve grafik özet brifi. Yeni araştırma önerisi, kabul edilen stres eşiği altında oda–periyot sayısını minimize etmektir; deney sonucu veya onaylanmış ek kapsam değildir.

**Bağımsız inceleme:** Üç teslim, dört yetkinlik, önerilen yapı ve isteğe bağlı GitHub ayrımı uygun bulundu; sayfa bütçesi 9,5 + 0,5 = 10 olarak kontrol edildi. Yeni deneyde optimum kanıtı olmadan “gerekli minimum oda” denmemesi ve tek-oda durumunda $M$ hedefinin sabitliğinin kontrol edilmesi bulguları giderildi. Ertelenen bulgu yok; gerçek teslimler henüz üretilmedi.

**Güncel kontrol kaydı:** 21 wiki sayfası ve katalog üzerinde **256 yerel bağlantı** kontrol edildi; 0 kırık bağlantı, 0 orphan sayfa, 21/21 geçerli YAML/Cross-Links. Tablo hücreleri, kod/display-math blokları ve Türkçe karakter kaybı taraması temiz. Önerilen makale bütçesi rezerv dahil 10 sayfa olarak hesaplandı. 11 ham dosyanın SHA-256 değerleri çalışma başlangıcıyla aynı. Önceki günlük içeriği byte düzeyinde korunarak yeni kayıtlar eklendi. Önceki 19 sayfa/201 bağlantı sayıları ilk tur içindir.

## Cross-Links

- [Paylaşılan yönerge ve gereksinimler](project-requirements.md)
- [Makale ve teslim planı](paper-and-delivery-plan.md)

- [Proje rehberi](exam-timetabling-project.md)
- [İyileştirme planı](wiki-improvement-plan.md)
- [Araştırma fikirleri](research-ideas-and-decisions.md)
- [Ana katalog](../../index.md)
- [Append-only işlem günlüğü](../../log.md)

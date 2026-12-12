---
title: Dönem projesi yönergesi ve gereksinim matrisi
category: project
sources:
  - Kullanıcının 2026-12-10 tarihli mesajında paylaştığı dönem projesi yönergesi
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf
updated: 2026-12-10
tags: [requirements, assignment, ieee, deliverables, traceability]
---

# Proje yönergesi ve gereksinim matrisi

> **Kaynak:** Kullanıcının 2026-12-10 tarihinde bu sohbette paylaştığı İngilizce proje yönergesi. Aşağıdaki metin bu proje için gereksinim kaynağıdır; bir PDF veya ders sitesi bağımsız olarak doğrulanmış gibi gösterilmez. `docs/` değişmez alanına dosya eklenmedi. Önceki wikideki “teslim şartları teyit bekliyor” durumu bu yeni kaynakla güncellenmiştir.

## 1. Paylaşılan yönergenin metni

Görsel satır boşlukları dışında içerik korunmuştur:

> In the term project, you take a computer engineering problem, write it as an optimization problem, and solve it. You then explain what you did in a short research paper. You will submit three things:
>
> 1. a paper in IEEE format, at most 10 pages,
> 2. the code that produces every result in the paper,
> 3. a graphical abstract.
>
> The project should show that you can do four things: model a problem, choose a method that fits its structure, implement it, and judge the result critically.
>
> Suggested structure for paper:
>
> - Abstract (150–250 words) and Index Terms
> - I. Introduction: the problem, why it matters, your contribution
> - II. Related Work
> - III. Problem Formulation: decision variables, objective, constraints, and the class of the problem (LP, QP, convex, integer, …)
> - IV. Method: the algorithm(s) you used and why they fit the problem
> - V. Experimental Setup: data, parameters, hardware, baseline
> - VI. Results and Discussion
> - VII. Conclusion and limitations
> - References
>
> You can keep the code in a GitHub repository.

## 2. Zorunlu, önerilen ve isteğe bağlı olanlar

| Kimlik | Gereksinim | Statü | Bu projedeki karşılığı |
|---|---|---|---|
| G1 | Bilgisayar mühendisliği problemini optimizasyon olarak yaz ve çöz | Temel görev | Sınav–periyot–derslik ataması; matematiksel model ve hesaplanmış çizelge |
| G2 | IEEE biçiminde, en fazla 10 sayfalık kısa araştırma makalesi | Zorunlu teslim 1 | Nihai makale PDF'i; şablon ve sayfa sayısı kontrolü |
| G3 | Makaledeki **her sonucu üreten kod** | Zorunlu teslim 2 | Deneyler, puan doğrulaması, sayısal özetler, tablolar ve şekiller için üretim zinciri |
| G4 | Grafik özet | Zorunlu teslim 3 | Problem → yöntem → doğrulanmış çıktı → ana bulgu akışı |
| G5 | Modelleme, yapıya uygun yöntem seçimi, uygulama, eleştirel değerlendirme | Gösterilmesi gereken dört yetkinlik | Aşağıdaki kanıt matrisi |
| G6 | Abstract 150–250 kelime + Index Terms ve I–VII bölümleri + References | **Önerilen makale yapısı** | Çalışma planında bu yapı benimsenir; kelime aralığı bu önerinin hedefidir |
| G7 | GitHub deposu | **İsteğe bağlı barındırma** | Kod teslimi zorunlu; GitHub hesabı, herkese açık depo veya GitHub yayını zorunlu değildir |

Sunum süresi ve AI beyanı, bu metinden ayrı olarak [yerel müfredatın s. 1–2'sinden](../../docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf) gelir: 15. haftada 15 dakika sunum + canlı demo; AI yardımı kullanıldıysa raporda nasıl kullanıldığı açıklanır. Teslim tarihi, belirli IEEE Word/LaTeX şablonu ve grafik özetin boyut/dosya türü bu paylaşılan metinde verilmemiştir.

**Planlama varsayımı:** Aksi yönde ders duyurusu gelmedikçe başlık, yazarlar, özet, şekiller ve kaynakça dahil makale PDF'inin tümünü 10 sayfa içinde tut. Bu, yönergenin belirtmediği istisnalara güvenmemek için seçilen çalışma politikasıdır. Grafik özet ayrı bir teslim olarak hazırlanır; boyut kuralı uydurulmaz.

## 3. Dört yetkinliği görünür kanıta dönüştürmek

| Yetkinlik | Makaledeki kanıt | Kod/çıktı kanıtı | Yetersiz kalan yaklaşım |
|---|---|---|---|
| Modellemek | Kümeler, parametreler, karar değişkenleri, hard/soft kısıtlar, amaç, MILP sınıfı ve varsayımlar | Küçük elle çözülmüş örnekler; atama ve kapasite doğrulaması | Yalnız zaman çizelgesi görseli göstermek |
| Uygun yöntem seçmek | Ayrık/doğrusal yapıya MILP; başlangıç için Greedy; zaman sınırlı iyileştirme için SA gerekçesi | Aynı veri/amaç/bütçede karşılaştırma; varsa geçerli alt sınır | Çok sayıda algoritmayı gerekçesiz sıralamak |
| Uygulamak | Veri akışı, algoritma adımları, solver rolü ve bağımsız validator | Çalıştırma talimatı, parametreler, sürümler, testler, tüm sonuçların yeniden üretimi | Yalnız ekran görüntüsü veya eksik notebook |
| Eleştirel değerlendirmek | Başarısız koşullar, optimalite sınırı, farklı seed'ler, gerçek veri sınırlamaları ve ödünleşim | Timeout/ihlal kayıtları, bileşen puanları, ablation ve duyarlılık | Yalnız en iyi koşuyu gösterip yöntemi üstün ilan etmek |

Bunlar kanıt önerileridir; öğretim elemanının sayısal puanlama rubriği verilmediği için yüzde/puan ağırlığı icat edilmez. Hazır MILP solver'ı kullanmak, bütün branch-and-bound algoritmasını yeniden yazma zorunluluğu doğurmaz; kendi modelleme, veri, yöntem ve doğrulama katkıları açıklanır.

## 4. Bu yönergenin istemediği ek yükler

Yeni bir algoritmayı ilk kez icat etme, tüm metaheuristic ailelerini uygulama, tam ITC-2007 uyumu, halka açık gerçek öğrenci verisi veya bir web uygulaması bu metinde zorunlu tutulmuyor. İyi tanımlanmış problem, çalışan uygulama ve dürüst değerlendirme çekirdektir. Genişletme yapılacaksa [fikirler sayfasından](research-ideas-and-decisions.md) bir ana araştırma sorusu seçilir; diğerleri gelecek çalışma olarak kalabilir.

## 5. Kabul durumu

| Teslim | Şu anki durum | Tamamlanınca doğrulanacak |
|---|---|---|
| Makale | Henüz yazılmadı; [bölüm/sayfa planı](paper-and-delivery-plan.md) mevcut | IEEE şablonu, toplam ≤10 sayfa, eksiksiz iddia/kaynak ve önerilen özet uzunluğu |
| Kod | Solver/deney uygulaması henüz yok | Bütün makale sonuçlarının veri ve yapılandırmalardan üretilebilmesi |
| Grafik özet | [Tasarım brifi](paper-and-delivery-plan.md) mevcut; görsel üretilmedi | Nihai model/yöntem/bulguyla tutarlı, okunabilir teslim dosyası |

Wiki bu teslimleri planlar; wiki sayfasının varlığı, makale/kod/grafik tesliminin tamamlandığı anlamına gelmez.

## Cross-Links

- [Proje başlangıç sayfası](exam-timetabling-project.md)
- [Makale ve teslim planı](paper-and-delivery-plan.md)
- [Matematiksel model](mathematical-model.md)
- [Deney protokolü](experimental-protocol.md)
- [Fikirler ve kapsam kararları](research-ideas-and-decisions.md)
- [Ders genel görünümü](../course-overview.md)

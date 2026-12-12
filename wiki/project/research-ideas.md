---
title: Ek araştırma fikirleri (Aralık 2026 literatür taraması)
category: project
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf (Week 15 canlı demo)
  - docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf (Slide 6, Slide 15)
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf (Slides 12-14)
  - Web araştırması 2026-12-10 (bkz. references.md)
updated: 2026-12-10
tags: [ideas, lp-bound, pareto, sensitivity, warm-start, demo, cp-sat]
status: AÇIK — karar research-ideas-and-decisions.md içinde verilir
---

# Ek araştırma fikirleri

> **Rol:** Bu sayfa [Araştırma Fikirleri ve Kararlar](research-ideas-and-decisions.md) sayfasını **tamamlar**; onun yerini almaz. Oradaki öneri aynen geçerlidir:
> 1. önce **Greedy, MILP ve Greedy+SA** karşılaştırması;
> 2. sonra **tek ana genişletme**: önce az değişiklikle onarım, ikinci aday adalet.
>
> Aşağıdaki fikirler o sayfada bulunmayan ve literatür taramasından çıkan **ek adaylardır**. Bunlar hipotezdir; yenilik veya üstünlük iddiası taşımaz.

## 1. Zaten kanonik sayfada olan fikirler (tekrar edilmedi)
Bu fikirlerin ayrıntısı ve kararı [research-ideas-and-decisions.md](research-ideas-and-decisions.md) içindedir:
- az değişiklikle onarım,
- öğrenci adaleti ($L_1$ / $L_\infty$),
- MILP destekli yerel arama (LNS),
- kapasite belirsizliği,
- açıklanabilir fizibilite raporu,
- stres–oda takası.

Literatür taramasının bunlara eklediği teknik ayrıntılar:
- **LNS:** yıkım operatörleri, MIP start ve uyarlamalı komşuluk boyutu, [heuristics-and-metaheuristics.md §5](heuristics-and-metaheuristics.md).
- **Adalet:** literatür dayanağı Muklason vd. 2017 ([references.md](references.md)). Week 2'deki *normu seçmek amacı seçmektir* fikri ve Lab 2'deki ortalama / medyan / orta-aralık örneğiyle doğrudan bağlantılıdır.

## 2. Yeni ek adaylar
| # | Fikir | Neden değerli | Ders bağı | Ek yük | Risk |
|---|---|---|---|---|---|
| E1 | **"Gap'i açıklamak": formülasyon gücü çalışması.** Pairwise, clique ve clique + pencere formları için kök LP sınırı ve son MIP gap'i | MILP'in *neden* zorlandığını gösterir; "sonucu eleştirel değerlendirme" yetkinliğinin en doğrudan kanıtıdır | Wk 2 konvekslik, Wk 3 LP, Wk 12 | **Düşük** | **Düşük** |
| E2 | **Yeniden çözümle duyarlılık:** +1 oda, −1 gün, kapasite −%10 | Week 4'teki gölge fiyatın tamsayılı karşılığı; "ILP dualleri fiyat değildir" eleştirisini de içerir | Wk 4 Slides 12–14 | Düşük | Düşük |
| E3 | **ε-kısıt Pareto eğrisi: sınav günü sayısı ↔ öğrenci stresi** | Yönetici sorusunu cevaplar: "2 gün kısaltırsak öğrenciler için ne kadar kötüleşir?" | Wk 1 Slide 6 (çok amaçlı) | Düşük–Orta | Düşük |
| E4 | **Aynı model, iki motor: HiGHS (B&B) ↔ CP-SAT** | Karşılaştırmanın kendisi bir sonuçtur; ikisi de ücretsiz | Wk 12 | Düşük | Düşük |
| E5 | **SA çözümüyle MILP sıcak başlatma** | Optimuma ulaşma süresi ve zaman sınırındaki gap üzerindeki etkisi kolayca ölçülür | Wk 12 + Wk 14 | **Düşük** | Düşük |
| E6 | **Örnek özelliği analizi:** MILP hangi yoğunluk ve boyutta SA'yı geçiyor? | "Hangi yöntem ne zaman?" kılavuzu çıkar | Wk 1 Slide 15 | Düşük–Orta | Düşük |
| E7 | **Etkileşimli what-if demosu** (Streamlit: oda ve gün değiştir, canlı yeniden çöz) | Week 15'te **canlı demo zorunlu**; demoyu güçlendirir | Sunum | Düşük–Orta | Düşük (mühendislik işidir, makalede kısa tutulmalı) |
| E8 | Binalar arası yürüme cezası (aynı gün, ardışık, farklı fakülte) | Akdeniz kampüsüne özgü gerçek bir kural | Wk 13 (mesafeler) | Orta | Düşük |
| E9 | 2. aşama olarak gözetmen ataması (taşıma veya atama LP'si) | LP ve dualiteyi yeniden kullanır | Wk 3–4 | Düşük–Orta | Düşük |

⚠ Kanonik sayfa, 10 sayfaya sığmak için **tek ana genişletme** önerir. Ek adaylardan **E1, E2 ve E5** ana genişletme sayılmaz: değerlendirme bölümüne düşük maliyetle eklenebilen *eleştirel analizler*dir. **E3, E7 ve E8** ise ana genişletmeyle yarışır.

## 3. Önerilen birleşik paket (öneridir, karar değildir)
1. **Çekirdek** (kanonik): Greedy (DSATUR), MILP ve Greedy+SA. MILP'i HiGHS ve CP-SAT ile çöz (E4).
2. **Tek ana genişletme** (kanonik): az değişiklikle onarım **veya** adalet.
3. **Değerlendirme eklentileri:**
   - LP-sınır tablosu (E1),
   - yeniden çözüm duyarlılığı (E2),
   - SA ile sıcak başlatma (E5),
   - Wilcoxon ve Friedman testleri ([experiment-methodology.md](experiment-methodology.md)).
4. **Sunum:** Streamlit what-if demosu (E7). Kanonik genişletme onarım seçilirse demo doğrudan onu gösterir.

> [!IMPORTANT]
> Kullanıcının karar vermesi gerekenler (kanonik sayfadaki §7 kararlarına ek):
> - **(a)** E1, E2 ve E5 değerlendirme bölümüne eklensin mi?
> - **(b)** Week 15 demosu Streamlit ile mi yapılsın?
> - **(c)** CP-SAT ikinci motor olarak eklensin mi?

## Cross-Links
- [Araştırma Fikirleri ve Kararlar (kanonik)](research-ideas-and-decisions.md)
- [Formulation Deep-Dive](formulation-deep-dive.md) (E1: §4)
- [Solvers & Tooling](solvers-and-tooling.md) (E2, E4, E5)
- [Heuristics & Metaheuristics](heuristics-and-metaheuristics.md)
- [Proje Rehberi](exam-timetabling-project.md)

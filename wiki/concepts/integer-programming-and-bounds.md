---
title: Projeye köprü — tamsayılı programlama, gevşetme ve optimalite
category: concept
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_03.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf
  - https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html
updated: 2026-12-10
tags: [integer-programming, lp-relaxation, branch-and-bound, bounds, project-bridge]
---

# Tamsayılı programlama ve alt sınırlar

> **Kaynak durumu:** Week 03 LP geometrisi ve Week 04 dualiteye dayanan ek proje sentezi. Müfredatta Week 12 tamsayılı programlama var; **Week 12 slaytları depoda yoktur**. Aşağıdaki açıklama o slaytların özeti değildir.

## 1. Neden LP çözümünü yuvarlamıyoruz?

İkili değişkenin LP gevşetmesi $x\in\{0,1\}$ yerine $0\le x\le1$ kullanır. Kesirli bir sınav ataması fiziksel olarak uygulanamaz; ayrı ayrı yuvarlamak her sınavın tam bir kez atanmasını veya kapasite koşulunu bozabilir. [SciPy MILP örneği](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html) de yuvarlamanın tamsayılı optimumu vermek zorunda olmadığını gösterir.

Kendi küçük örneğimiz: iki sınav, aynı periyot, tek 100 kişilik oda ve her sınav 60 öğrenci. Kesirli oda değişkenleri $y_1=y_2=0.6$, $y_1+y_2\le1$ sağlamaz; LP bile bunu eler. Buna karşılık iki 60 kişilik oda, 100 öğrencili **tek** sınav için LP'de $y_1=1,y_2=2/3$ kapasiteyi karşılar; ikili model iki odanın tamamını ayırır. Oda sayısı gevşetme alt sınırı $5/3$, tamsayılı optimum 2 olur.

## 2. Sınır yönleri

Aynı minimizasyon amacı için:

$$z_{LP}^*\le z_{IP}^*\le f_0(\widehat x)=UB,$$

burada $\widehat x$ tam ve fizibil tamsayılı çözümdür. LP fizibil kümesi daha geniş olduğu için optimumu daha küçük olabilir. Maksimizasyonda yön tersine döner. Bir heuristic çözüm üst sınır verebilir, optimalite kanıtı vermez.

**Geçerlilik koşulu:** Aynı veriler, hard constraints, yardımcı değişkenler ve amaç katsayıları kullanılmalı; yalnızca tamsayılılık gevşetilmeli. Sadece yakınlık cezası için hesaplanan alt sınır, stres+oda ağırlıklı toplamının aynı ölçekteki alt sınırı gibi raporlanmaz.

## 3. Branch-and-Bound ve kesmeler

1. Kök LP gevşetmesini çöz; kesirli çözüm alt sınır verir.
2. Kesirli bir tamsayı değişkeninde dallan; örneğin $x\le\lfloor\bar x\rfloor$ ve $x\ge\lceil\bar x\rceil$.
3. Bir dal uygunsuzsa veya dalın geçerli alt sınırı incumbent'tan iyi olamıyorsa elenir.
4. Daha iyi fizibil tamsayılı çözüm bulunursa incumbent güncellenir.
5. Açık dalların sınırlarıyla incumbent arasındaki fark kapanırsa, seçilen toleranslar içinde optimalite doğrulanır.

Geçerli kesmeler bütün tamsayılı fizibil noktaları korur, bazı kesirli noktaları eler. Branch-and-cut, dallanma ile kesmeleri birlikte kullanır. Presolve ve primal sezgiseller de pratik çalışma süresini etkiler; “her düğümde yalnız Simplex çalışır” ifadesi bütün solver'lar için doğru değildir.

Kök LP optimumu, kesmelerle güçlendirilmiş kök sınırı ve arama sonundaki global best bound farklı kayıtlardır. Örneğin son bound 80 ve incumbent 100 ise gerçek optimum $[80,100]$ aralığındadır; 100'ün optimal olduğu henüz kanıtlanmamıştır.

## 4. Çatışma grafiğinde clique güçlendirmesi

$a,b,c$ sınavları karşılıklı çatışsın. Bir periyotta çift kısıtları:

$$x_a+x_b\le1,\quad x_a+x_c\le1,\quad x_b+x_c\le1.$$

Kesirli $(1/2,1/2,1/2)$ bunları sağlar. Clique eşitsizliği $x_a+x_b+x_c\le1$ bu noktayı eler; tamsayılı fizibil çözümler değişmez. Her öğrenciye ait sınav kümesi bir clique'tir; bazı büyük clique'ler tek öğrenciye ait olmayabilir.

Bir bulunmuş clique'in boyutu gerekli periyot sayısı için alt sınırdır. Greedy boyama renk sayısı üst sınırdır; kromatik sayı olduğu iddia edilemez. Ek oda/müsaitlik kuralları nedeniyle gerekli periyot sayısı grafik boyama alt sınırını aşabilir.

## 5. Simetri: yalnız gerçekten eşdeğer kaynaklarda

Kapasitesi, müsaitliği, donanımı, konumu ve maliyeti tamamen aynı iki oda yer değiştirince aynı kalitede çözüm oluşabilir. Geçerli simetri kırma aramayı azaltabilir. Farklı kapasite veya maliyetli odalara sırf adları benziyor diye sıra kısıtı koymak gerçek optimumu kesebilir.

Benzer şekilde farklı tarih/ceza/müsaitlik taşıyan periyotlar birbirinin simetrisi değildir. Önce veri profilinde eşdeğerlik tanımı kurulmalı, sonra küçük tam taramayla optimumun korunduğu doğrulanmalıdır.

## 6. Duyarlılık: odanın değeri ayrık olabilir

LP duali kaynağın küçük RHS değişimi için yerel fiyat verebilir. Tamsayılı çizelgelemede tek oda eklenmesi problemi bir anda fizibil yapabilir veya hiç yarar sağlamayabilir. [Week 04, Slayt 14](../../docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf) tamsayılı modelde LP gölge fiyatlarını doğrudan yorumlamamayı söyler. Kurum kararı için senaryoyu yeniden çöz; optimum ispatlanamadıysa incumbent farkıyla kesin kaynak değerini karıştırma.

## Cross-Links

- [LP ve Simplex](linear-programming-and-simplex.md)
- [Dualite ve duyarlılık](duality-and-sensitivity.md)
- [Matematiksel sınav modeli](../project/mathematical-model.md)
- [Algoritmalar ve doğrulama](../project/algorithms-and-validation.md)
- [Deney protokolü](../project/experimental-protocol.md)

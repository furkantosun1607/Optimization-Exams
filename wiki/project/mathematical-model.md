---
title: Sınav çizelgeleme için doğrulanabilir MILP modeli
category: project
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf
  - https://people.cs.nott.ac.uk/pszrq/data.htm
  - https://muller.unitime.org/itc2007.pdf
updated: 2026-12-10
tags: [milp, formulation, capacity, linearization, exam-timetabling]
---

# Matematiksel model: önce hangi problemi çözüyoruz?

> **Durum:** Uygulama için önerilen, kendi türetimimiz olan proje modeli. Gerçek kurum kuralları henüz veri üzerinde doğrulanmadı. Bu sayfa matematik için tek başvuru noktasıdır; çalışan solver veya deney sonucu değildir.

## 1. Temel kapsam ve benchmark sınırı

Temel modelde her sınav tek bir periyotta başlar ve o periyot içinde biter. Bir sınav birden fazla dersliğe bölünebilir; bir derslik aynı periyotta yalnızca bir sınava ayrılır. Gözetmenlerin tek tek atanması ilk sürüme dahil değildir. Öğretim elemanı çakışması, sınavla ilişkili sabit kişiler üzerinden kontrol edilir.

Bu kurum modeli, ITC-2007 ile özdeş değildir. ITC sınav modelinde bir sınav bir oda ve periyoda atanır; uygun sınavlar aynı odayı paylaşabilir. Karşılaştırma için [Müller, §2.1, PDF s. 2–3](https://muller.unitime.org/itc2007.pdf). Carter/Toronto'nun özgün biçiminde oda kısıtları yoktur; ayrıntı [veri sayfasındadır](data-and-benchmarks.md).

**Süreler:** Süreyi $\ell_e$ dakika, periyot uzunluğunu $L_t$ dakika göster. $\ell_e\le L_t$ koşulu aday periyot belirler. İki periyoda yayılan sınav, bu modelde yalnızca süre alanını değiştirerek temsil edilemez; oda, öğrenci ve öğretim elemanı için bütün örtüşen zaman aralıklarını işgal eden yeni bir model gerekir.

## 2. Kümeler, parametreler ve değişkenler

| Sembol | Tanım |
|---|---|
| $E,R,T,U$ | Sınavlar, derslikler, kronolojik periyotlar, tekil öğrenciler |
| $E_u$ | Öğrenci $u$'nun gireceği sınav kümesi |
| $n_e$ | Sınava kayıtlı tekil öğrenci sayısı; $n_e=\lvert\{u:e\in E_u\}\rvert>0$ |
| $C_r$ | Normal ders kapasitesi yerine **sınav oturma kapasitesi** |
| $b_e$ | Sınavın kullanılabileceği en fazla derslik sayısı; tek derslik için $b_e=1$ |
| $K_{ij}$ | İki sınavın ortak öğrenci sayısı; $i<j$ biçiminde tek kez tutulur |
| $G$ | $\{(i,j):i<j,K_{ij}>0\}$; öğrenci çatışma grafiğinin kenarları |
| $I$ | Aynı anda bulunması gereken ortak öğretim elemanı olan sınav çiftleri |
| $A_{et}$ | Sınav–periyot uygunluğu; süre ve sabit sınav müsaitliğini içerir |
| $B_{ert}$ | Sınav–oda–periyot uygunluğu; oda müsaitliği ve gerekli donanımı içerir |
| $p_t$ | Geç saat vb. için önceden tanımlı, negatif olmayan periyot cezası |

$x_{et}\in\{0,1\}$ sınavın periyodunu; $y_{ert}\in\{0,1\}$ kullanılan derslikleri belirler. Uygun olmayan indisler için değişken yaratmamak veya değişkeni sıfıra sabitlemek eşdeğerdir. $t$ aritmetiği periyot sırasıdır; tarih/saat uzaklığı değildir.

## 3. Hard constraints

**H1 — Tam ve tek atama**

$$\sum_{t\in T}x_{et}=1\qquad\forall e\in E.$$

**H2 — Öğrenci ve sabit öğretim elemanı çakışması**

$$x_{it}+x_{jt}\le1\qquad\forall(i,j)\in G\cup I,\ t\in T.$$

Öğrenci bazında $\sum_{e\in E_u}x_{et}\le1$ yazmak da mümkündür. İkili değişkenler için aynı çatışmaları engeller; LP gevşetmesinde bir öğrenciye ait clique eşitsizliği çift kısıtlarından daha güçlü olabilir.

**H3 — Derslik dışlayıcılığı**

$$\sum_{e\in E}y_{ert}\le1\qquad\forall r,t.$$

**H4 — Zaman bağlantısı, derslik sayısı, kapasite**

$$y_{ert}\le x_{et},\qquad
x_{et}\le\sum_{r\in R}y_{ert}\le b_ex_{et}\qquad\forall e,t,$$

$$\sum_{r\in R}C_ry_{ert}\ge n_ex_{et}\qquad\forall e,t.$$

Bu kapasite koşulu, öğrenciler arasında farklı donanım/erişilebilirlik ihtiyacı olmayan temel problem için yeterlidir: aynı sınavın öğrencileri ayrılmış koltuklara dağıtılabilir. Öğrenciye özgü ihtiyaçlar veya bireysel oda ataması raporu gerekiyorsa öğrenci–derslik ataması ayrı değişkenlerle genişletilmelidir. Bir öğretim elemanının bölünmüş sınavın tüm odalarında bulunabildiği varsayılmaz; bunun için gözetmen alt problemi gerekir.

**H5 — Müsaitlik ve uygunluk**

$$x_{et}\le A_{et},\qquad y_{ert}\le B_{ert}\qquad\forall e,r,t.$$

Sabit sınav: $x_{e\bar t}=1$. Tarih değişmezliği, öncelik ve aynı periyot zorunluluğu gibi ek kurallar yalnızca kurum tarafından doğrulandıklarında eklenir; birbirleriyle çelişmeleri ön kontrolde raporlanır.

## 4. Yakın sınav cezası: her iki sıra da sayılmalı

Kronolojik periyot uzaklığı $\delta=|t-t'|$ için Carter tipi katsayıyı şöyle tanımlayalım:

$$h(\delta)=\begin{cases}2^{5-\delta},&1\le\delta\le5,\\0,&\delta>5.\end{cases}$$

$\delta=0$ öğrenci çatışmasıdır; soft ceza yerine H2 ile yasaklanır. $t_i,t_j$ sınav atamaları ise ham stres:

$$P=\sum_{(i,j)\in G}K_{ij}h(|t_i-t_j|).$$

Normalize Carter puanı $P/|U|$ olur; payda kayıt sayısı veya sınav sayısı değildir. Bu gösterimde uzaklık, **periyot indeks farkıdır**; aradaki boş periyot sayısı $\delta-1$'dir. [Benchmark tanımı ve değerlendirme aracı](https://people.cs.nott.ac.uk/pszrq/data.htm).

### Kesin doğrusal gösterim

$Q=\{(i,j,t,t'):(i,j)\in G,\ 1\le|t-t'|\le5\}$ olsun. Her eleman için $q_{ijtt'}\in[0,1]$:

$$q_{ijtt'}\le x_{it},\qquad q_{ijtt'}\le x_{jt'},\qquad
q_{ijtt'}\ge x_{it}+x_{jt'}-1.$$

$$P=\sum_{(i,j,t,t')\in Q}K_{ij}h(|t-t'|)q_{ijtt'}.$$

İkili $x$ değerleri bu üç eşitsizlikle $q$'yu çarpıma eşitler; $q$ için ayrıca tamsayılılık gerekmez. Yalnızca $t'=t+k$ kullanılırsa sınav $j$ önce yapıldığında ceza kaybolur. $Q$ hem $t<t'$ hem $t>t'$ içerir; sınav çifti yalnızca $i<j$ ile tutulduğu için çift sayım oluşmaz. Pozitif amaç katsayısı altında yalnız alt eşitsizlik optimizasyon değeri için yeterli olabilir; üst eşitsizlikler puan değişkeninin anlamını amaç ağırlığından bağımsız korur.

**Boyut:** Sabit 5-periyot ufku için yaklaşık $O(|G||T|\cdot5)$ yardımcı değişken gerekir; gerçek katsayı iki zaman sırasını da içerir. Gün/saat tabanlı başka bir cezada $Q$ o cezanın sıfır olmayan periyot çiftlerinden yeniden üretilir.

## 5. Derslik maliyeti ve gerçek boş koltuk

Toplam oda kullanımı $M=\sum_{e,r,t}y_{ert}$ olsun. Ayrılmış odalardaki boş koltuk sayısı:

$$W=\sum_{e,r,t}C_ry_{ert}-\sum_{e\in E}n_e.$$

H1–H4 altında $W\ge0$. Sınavın 100 öğrencisi iki 60 kişilik odaya bölünürse gerçek boş kapasite $120-100=20$'dir. Eski $\sum(C_r-n_e)^+y_{ert}$ ifadesi aynı örnekte sıfır verir; öğrenci sayısını oda başına düşmek yanlıştır.

Kullanılan kapasitenin doluluk oranı $\sum_en_e/\sum_{e,r,t}C_ry_{ert}$ olarak tanımlanabilir. **Bütün kullanılabilir oda–periyot kapasitesi** payda yapılırsa başka bir metrik ölçülür; deney tablosunda ikisini aynı isimle kullanma.

## 6. Amaç ve tercihlerin yönetimi

Önerilen başlangıç amacı:

$$\min f_0(x,y,q)=\alpha P/|U|+\beta W+\gamma M+\eta\sum_{e,t}p_tx_{et},$$

burada bütün ağırlıklar negatif değildir; birimleri ve sayısal değerleri deney yapılandırmasında kayıtlıdır. Carter puanı ile koltuk sayısını doğrudan toplamak birim tercihi içerir; ağırlıklar rastgele seçilip bilimsel sonuç gibi sunulmamalıdır. Önce bileşenleri ayrı raporla.

Tercih önceliği kesinse ardışık optimizasyon daha açıklayıcı olabilir: önce $P$ için kanıtlı optimumu $P^*$ bul, sonra $P\le P^*$ altında oda maliyetini azalt. İlk aşama zaman aşımıyla bittiyse yalnızca bulunan incumbent eşiği kullanılmış olur; buna global leksikografik optimum deneme. $P\le(1+\varepsilon)P^*$ altında adalet optimizasyonu bir genişletme önerisidir; [fikir sayfasına](research-ideas-and-decisions.md) bak.

## 7. Somut kontrol örnekleri

| Durum | Beklenen davranış |
|---|---|
| Ortak 3 öğrencili iki sınav, 1 periyot fark | Ham $P=3\times16=48$; sınavların zamanları yer değiştirince yine 48 |
| Aynı çift, 5 periyot fark | Ham $P=3$ |
| Aynı çift, 6 periyot fark | Ham $P=0$ |
| Aynı çift aynı periyotta | H2 ihlali; kabul edilemez |
| 100 öğrenci, 60+60 kapasiteli iki oda | $W=20$, $M=2$; $b_e=1$ ise uygunsuz |
| Sınav 120 dakika, periyot 90 dakika | $A_{et}=0$ |
| Günün son periyodu ve ertesi günün ilk periyodu | Carter indeks uzaklığı 1 olabilir; kurumun “aynı gün ardışık” cezası sıfırdır |

## 8. Sınıflandırma ve ders bağlantısı

Model doğrusal, ikili kararları nedeniyle ayrık ve genel olarak konveks olmayan bir MILP'tir. Grafik boyamadan indirgeme yönü **grafik boyama $\le_p$ sınav çizelgeleme** şeklindedir: her düğüme bir sınav ve yalnız o sınava giren bir öğrenci; her kenara da iki uç sınava giren ayrı bir ortak öğrenci oluştur. Böylece izole düğümlerde bile $n_e>0$ olur ve grafik tam korunur. Oda sayısını/kapasitesini bağlayıcı olmaktan çıkar, bütün periyotları uygun yap, soft maliyeti kapat; $k$ periyotta fizibilite $k$-boyanabilirliğe eşdeğer olur. Böylece genel fizibilite problemi sabit $k\ge3$ için NP-zordur. Bu, her küçük örneğin zor olduğunu veya kesin solver'ın çözüm bulamayacağını söylemez.

Yerel temeller: [Week 01, Slayt 17 ve 19](../../docs/27G_CSE413_5013_Optimization_Theory_Week_01.pdf); tamsayılı duyarlılık uyarısı: [Week 04, Slayt 14](../../docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf). Week 12 slaytları depoda bulunmuyor.

## Cross-Links

- [Proje başlangıç sayfası](exam-timetabling-project.md)
- [Veri ve benchmark sözleşmesi](data-and-benchmarks.md)
- [Algoritmalar ve bağımsız doğrulama](algorithms-and-validation.md)
- [Tamsayılı programlama ve alt sınırlar](../concepts/integer-programming-and-bounds.md)
- [Deney protokolü](experimental-protocol.md)

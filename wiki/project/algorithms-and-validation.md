---
title: Algoritmalar, bağımsız validator ve uygulama sırası
category: project
sources:
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf
  - https://ergo-code.github.io/HiGHS/stable/
  - https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html
  - https://developers.google.com/optimization/cp/cp_solver
  - https://muller.unitime.org/itc2007.pdf
updated: 2026-12-10
tags: [dsatur, simulated-annealing, milp, validator, implementation-roadmap]
---

# Algoritmalar ve doğrulama tasarımı

> **Durum:** Gelecekteki uygulama için tasarım; bu depoda henüz solver, benchmark runner veya test paketi yoktur. İlk hedef üç yöntemin aynı [modeli](mathematical-model.md) ve aynı puan fonksiyonunu değerlendirmesidir.

## 1. Önerilen mimari

```text
Ham kurum verisi / benchmark
            |
            v
Profil + veri doğrulama + ortak instance
            |
      +-----+------+----------------+
      |            |                |
      v            v                v
    Greedy       MILP           Greedy + SA
      |            |                |
      +------------+----------------+
                   |
                   v
     Bağımsız fizibilite ve puan hesabı
                   |
                   v
         Sonuç kaydı ve raporlar
```

Validator, solver'ın yardımcı değişkenlerinden veya solver'ın bildirdiği toplam maliyetten türetilmez. Nihai sınav–periyot–derslik atamalarını ham instance kurallarıyla yeniden değerlendirir. Ortak model hatasını azaltmak için küçük örneklerde ayrıca elle hesaplanan cevaplar kullanılır.

## 2. Greedy başlangıç: DSATUR + kapasite kontrolü

1. Henüz yerleşmemiş sınavlardan komşularında en fazla farklı periyot görüneni seç; eşitlikte derece, öğrenci sayısı ve son olarak sabit `exam_id` sırası kullan. Personel çatışmaları da seçim grafiğine eklenir.
2. Uygun ve çatışmasız periyot adaylarını geçici stres artışına göre sırala.
3. Her adayda uygun boş odaları bul. Tek oda halinde yeterli en küçük oda; bölünme halinde $b_e$ sınırına uyan kapasite toplamı ara.
4. Hiç aday bulunamazsa sınırlı geri izleme/yeniden başlatma uygula veya **greedy başarısız** sonucu döndür. Bu sonuç modelin uygunsuz olduğunun kanıtı değildir.

“First-fit her zaman oda atar” varsayımı yanlıştır: erken büyük oda ataması sonraki sınavı bloke edebilir. Greedy oda seçimi ile tam oda alt problemi farklı algoritmalardır; hangisinin kullanıldığı raporlanır. Tüm zaman atamalarını bitirip odaları sona bırakmak da fizibilite garantisi vermez.

Basit DSATUR uygulaması ve oda araması ayrı maliyetlerdir; bütün algoritmaya koşulsuz $O(|E|^2)$ deme. Çoklu oda alt kümelerini eksiksiz aramak $b_e$ ve oda sayısıyla pahalılaşabilir. Pratik hız ve başarısızlık oranı ölçülmelidir.

## 3. MILP: açıklanabilir referans çözüm

Önerilen başlangıç, dersle tutarlı olarak PuLP + HiGHS veya CBC'dir; alternatif olarak `scipy.optimize.milp` aynı lineer modeli seyrek matrislerle kurabilir. Modelleme katmanı ve solver ayrı kaydedilir. [Week 04, Slayt 16](../../docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf) bu ayrımı açıkça yapar.

[HiGHS belgeleri](https://ergo-code.github.io/HiGHS/stable/) LP/MILP ve sürekli konveks QP desteğini tanımlar. Bu projede hedef MILP'tir; desteklenmeyen tamsayılı kuadratik modeli yanlışlıkla göndermemek için çarpımlar doğrusal hale getirilir. [`scipy.optimize.milp`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html) zaman sınırı, sonlandırma durumu ve primal/dual sınır alanlarını belgeler.

Her koşuda model kurma süresi, çözme süresi, durum metni/kodu, incumbent, varsa global alt sınır ve toleranslar kaydedilir. Sadece `success` bayrağı, zaman aşımında fizibil incumbent bulunup bulunmadığını anlamaya yetmez; atama varlığı ve bağımsız validator gerekir.

**Küçük örneklerde:** Bütün tamsayılılık kısıtları kaldırılmış aynı MILP'ten LP gevşetme optimumunu ayrıca hesapla. Solver'ın kesmelerden sonra bildirdiği global alt sınırı LP gevşetme optimumuyla aynı alan adı altında saklama; [alt sınır sayfasına](../concepts/integer-programming-and-bounds.md) bak.

## 4. SA: fizibil durumlar üzerinde iyileştirme

Başlangıçta tam ve fizibil çizelge şarttır. Greedy bunu bulamazsa yeniden başlatma veya MILP ile başlangıç çözümü ayrı bir aşama olarak kaydedilir. Başlangıç MILP maliyeti SA zamanından gizlenmez.

Önerilen komşuluklar:

| Hamle | Koruduğu yapı | Yeniden kontrol edilecekler |
|---|---|---|
| Tek sınav taşıma | Diğer sınavların ataması | Öğrenci/personel çatışması, süre, müsaitlik, oda tahsisi |
| İki sınavın periyotlarını takas | Her sınavın tek atanması | Her iki periyottaki bütün etkilenen çatışmalar ve odalar |
| Kempe bileşeni değiştirme | Seçilen grafikte iki renk arasındaki uygun boyama | Grafikte olmayan personel kuralları, sabit sınavlar, süre, oda ve müsaitlik |
| Aynı periyotta oda yeniden atama | Sınav periyotları ve öğrenci yakınlık cezası | Kapasite, oda sayısı, donanım ve dışlayıcılık |

Kempe hamlesi **oda fizibilitesini otomatik korumaz**. Taşınan sınavların iki periyottaki oda atamalarını birlikte onar; onarım başarısızsa hamleyi reddet. Reddedilen/üretilen/kabul edilen hamle sayısını ayrı tut. İleri bir seçenek, iki periyottaki oda tahsisini küçük MILP ile çözmektir; bu bir matheuristic genişletmesidir.

Fizibil adayın maliyet farkı $\Delta=f_{new}-f_{current}$ için:

$$\Pr(\text{kabul})=\begin{cases}1,&\Delta\le0,\\ \exp(-\Delta/\tau),&\Delta>0,\end{cases}\qquad \tau>0.$$

Soğutma $\tau\leftarrow a\tau$, $0<a<1$; sıcaklık yerine takvim sembolü $T$ kullanılmaz. Başlangıç sıcaklığı için pozitif pilot maliyet farklarının temsilci değeri $\widetilde\Delta$ ve hedef kabul oranı $p_0\in(0,1)$ ile $\tau_0=-\widetilde\Delta/\ln p_0$ kullanılabilir. Bu **kalibrasyon önerisidir**, kanıtlanmış en iyi ayar değildir; pilot süresi bütçeye girer. Pilot pozitif fark üretmezse yedek ayar açıkça kaydedilir.

Mevcut durum ve en iyi fizibil durum ayrı saklanır; son kabul edilen durum daha kötü olsa bile çıktı en iyi durumdur. $\Delta$ hesabını sadece etkilenen çiftlerde güncellemek hız kazandırabilir; periyodik tam puan hesabıyla uyuşması zorunludur. Simetrik olmayan veya onarım içeren aday üretiminde bu kabul kuralından teorik denge/optimal yakınsama garantisi çıkarma; burada pratik sezgiseldir.

## 5. CP-SAT ne zaman eklenmeli?

CP-SAT isteğe bağlı dördüncü yöntemdir; MILP'in başka adı değildir. [Resmi CP-SAT kılavuzu](https://developers.google.com/optimization/cp/cp_solver) tamsayı alanını ve çözüm durumlarını açıklar. Rasyonel katsayılar kullanılacaksa ölçekleme ve taşma sınırları kontrol edilmelidir. CP-SAT'in bildirdiği en iyi amaç sınırı bir **LP dual çözümü** olarak yorumlanmaz. Önce üç temel yöntemin doğrulaması ve deneyleri bitirilmelidir.

## 6. Validator çıktısı

| Alan | İçerik |
|---|---|
| `is_complete` | Her sınav için bir ve yalnız bir periyot var mı? |
| `hard_violations` | Kural kimliği, sınav/oda/periyot kimliği ve ihlal miktarı |
| `is_feasible` | Tamlık + bütün hard constraint kontrolleri |
| `score_components` | Ham/normalize stres, boş koltuk, oda sayısı, geç periyot maliyeti |
| `student_metrics` | Veri mevcutsa öğrenci başına ceza ve günlük yük |
| `profile` | Hangi problem kurallarının kontrol edildiği |

Kimliği olmayan sınav/oda, yinelenmiş oda listesi, periyot dışı değer, eksik sınav ve sayı olmayan alanlar geçersiz çıktıdır. Bunları sıfır ceza gibi değerlendirip başarı oranına katma. Fizibil olmayan çizelge için “iyi soft skor” başarı sayılmaz.

## 7. Uygulama aşamasında önce yazılacak anlamlı testler

| Test ailesi | Elle bilinen beklenti |
|---|---|
| Çatışma türetimi | Tekrarsız kayıtlarla $n_e$, simetrik $K$, sıfır diyagonal |
| Puan simetrisi ve sınırları | [Model tablosundaki](mathematical-model.md) 1/5/6 periyot örnekleri ve ters zaman sırası |
| Hard ihlal örnekleri | Aynı öğrenci/öğretim elemanı çakışması, kapalı oda, eksik sınav yakalanmalı |
| Bölünmüş sınav | 100 öğrenci + 60/60 oda: fizibil, $W=20$; $b_e=1$ ise uygunsuz |
| Gün sınırı | Carter puanı ve aynı-gün cezası farklı hesaplanmalı |
| Küçük tam tarama | 3–5 sınavlı örneğin MILP optimumu tüm atamaları sayarak bulunan optimuma eşit |
| Alt sınır | Aynı amaçla $z_{LP}\le z_{IP}^*\le UB$ |
| SA durum güvenliği | Kabul edilen hamle fizibil; delta ve tam puan eşit; best-so-far artmaz |
| Durum eşlemesi | Zaman aşımı + incumbent, zaman aşımı + çözüm yok, kanıtlı infeasible ayrılır |

Bu liste gelecekteki TDD iş sırasıdır; burada test paketi yazılmış veya geçmiş gibi sunulmaz.

## 8. Uygulama kilometre taşları

1. Gerçek dosyaları sözleşmeye eşleştir; veri manifesti ve açık kurum kararları oluşsun.
2. Küçük elle doğrulanmış örneklerle bağımsız validator ve puan hesabı.
3. Greedy ve MILP; küçük örneklerde tam tarama ve LP alt sınırı kontrolü.
4. SA; önceden belirlenen doğrulama setinde ayar seçimi.
5. Dondurulmuş test setinde deneyler; makale tablosu/şekilleri yalnız gerçek çıktıdan üret.

## Cross-Links

- [Proje başlangıç sayfası](exam-timetabling-project.md)
- [Matematiksel model](mathematical-model.md)
- [Veri ve benchmark profilleri](data-and-benchmarks.md)
- [Deney protokolü](experimental-protocol.md)
- [Alt sınırlar ve optimalite](../concepts/integer-programming-and-bounds.md)
- [Araştırma fikirleri](research-ideas-and-decisions.md)

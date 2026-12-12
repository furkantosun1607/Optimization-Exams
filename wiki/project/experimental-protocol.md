---
title: Adil ve yeniden üretilebilir deney protokolü
category: project
sources:
  - wiki/project/project-requirements.md
  - docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf
  - https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html
  - https://people.cs.nott.ac.uk/pszrq/data.htm
updated: 2026-12-10
tags: [experiments, reproducibility, optimality-gap, sensitivity, statistics]
---

# Deney protokolü

> **Durum:** Deney tasarımı önerisi. Aşağıdaki bütçe ve tekrar sayıları başlangıç değerleridir; ölçülmüş performans, hesaplanmış optimum veya tamamlanmış deney yoktur.

## 1. Sorular ve onlara cevap verecek deneyler

| Araştırma sorusu | Karşılaştırma | Temel ölçüt |
|---|---|---|
| Küçük örneklerde model doğru mu? | Tam tarama ve MILP | Aynı fizibilite ve aynı optimum |
| Aynı zaman bütçesinde hangi yöntem daha kullanışlı? | Greedy, MILP, Greedy+SA | Fizibilite oranı, doğrulanmış maliyet, ilk fizibil çözüm süresi |
| Büyük örnekte kalite nerede düşüyor? | Boyut, yoğunluk, kapasite sıkılığı ayrı değişsin | Zaman–kalite eğrisi ve alt sınır |
| Ek derslik/gün gerçekten yarar sağlıyor mu? | Aynı instance'ın kontrollü varyantları | Fizibilite ve bileşen bazında maliyet farkı |
| Seçilen genişletme işe yarıyor mu? | Temel yöntem + tek bileşen ekle/çıkar | Önceden belirlenmiş hedef ve maliyet artışı |

## 2. Veri bölümü ve ayar seçimi

Gerçek kurum verisini ayrı vaka çalışması olarak raporla; açık benchmark sonuçlarıyla tek bir ortalamada karıştırma. Gerçek veri tek instance ise tekrar eden algoritma koşularının, farklı üniversiteler üzerinde genellenebilirlik sağlamadığını açıkla.

Sentetik örnekler için öneri: 3 boyut $\times$ 3 kapasite/yoğunluk rejimi $\times$ 5 instance seed'i = 45 instance. Her rejimin parametrelerini önce sabitle. SA ayarları için ayrı bir doğrulama instance seti üret; test instance'ları ve seed'lerinde en iyi ayarı arama. Kayıt sayısı, süre, oda sayısı, toplam kapasite, $\rho$ ve müsaitlik oranını tablolaştır.

Carter için veri sürümü, hash ve sabit periyot sayısı aynı olmadan yayın skorlarını yan yana sıralama. Resmi ITC profili tamamlanmadıkça ITC skoruyla iddia kurulmaz. [Veri sözleşmesi](data-and-benchmarks.md).

## 3. Bütçeler ve tekrarlar

Başlangıç önerisi: küçük pilot koşular için 60 saniye, nihai yöntem karşılaştırması için koşu başına 300 saniye. Pilot ve nihai sonuçlar ayrı etiketlenir. SA için instance başına önceden listelenmiş 10 seed ile başla; çalışma süresi ve dağılım uygunsa 20 koşuya çık. Deney planını sonuçları gördükten sonra yalnız kazanan yöntemin tekrarını artıracak şekilde değiştirme.

Greedy tek seferlik deterministik referans olabilir. Rastgele tie-break veya restart kullanılırsa seed'leri ve toplam bütçesi kaydedilir. MILP tek deterministik koşu olarak sunulacaksa aynı ayar/hardware koşulu yazılır; birden çok seed/iş parçacığı denenirse toplam kaynak tüketimi gizlenmez.

**Eşit bütçe:** Ana ölçüm veri hazırlandıktan sonra yöntem başlangıcından son çıktıya kadar geçen wall-clock süredir; model kurma, başlangıç çizelgesi, onarım ve son doğrulama bu maliyete girer. Paylaşılan veri temizleme ayrıca raporlanır. Solver'ın `time_limit` değeri yalnız çözme evresine uygulanabilir; bu yüzden toplam süreyi ayrıca ölç, aşımı bildir ve katı toplam bütçe deneyinde kalan süreyi solver'a geçir. Harici sonlandırma kullanılıyorsa son güvenli incumbent kaydı gerekir. Tek iş parçacığı önerisiyle başla; yöntemler farklı sayıda çekirdek kullanırsa bunu açıkça raporla.

## 4. Ölçüt tanımları

| Ölçüt | Kesin anlam |
|---|---|
| Fizibilite oranı | Bağımsız validator'dan geçen tam çıktı sayısı / toplam koşu |
| $P$, $P/\lvert U\rvert$ | Ham öğrenci yakınlık cezası ve öğrenci başına değer |
| $W$, $M$ | Kullanılan odalardaki boş koltuk ve kullanılan oda–periyot sayısı |
| Doluluk | Kayıtlı öğrenci–sınav sayısı / kullanılan oda–periyot kapasitesi |
| Günlük yük | Öğrenci bazında aynı gün 2, 3 veya daha fazla sınav sayısı; eşik belirtilir |
| İlk fizibil süre | Yöntemin ilk kez tam ve fizibil atama bulduğu zaman |
| Best-so-far eğrisi | Zamana göre doğrulanmış en iyi fizibil amaç; öncesi boş/NA |
| LP alt sınırı | Aynı MILP'in bütün tamsayılılıkları gevşetilmiş problemin optimumu |
| Global alt sınır | MILP solver'ının sonlandırmadaki geçerli best bound değeri |

Son üçü birbirinin yerine kullanılamaz. [`milp` sonuç alanları](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.milp.html) incumbent ve bound ayrımını destekler. Ham solver gap'i olduğu gibi saklanır; karşılaştırmalı gösterim için kendi ortak tanımımız da ayrı alan olabilir:

$$g_{common}=100\frac{UB-LB}{\max(1,|UB|)}.$$

Bu proje metriği solver'ın kendi göreli gap formülüyle aynı olmak zorunda değildir. Yalnız geçerli, aynı amaçlı sonlu $LB,UB$ varsa hesaplanır. Hiç fizibil çözüm yoksa $UB$ ve gap `NA`; kanıtlı uygunsuzlukta amaç `NA` olur. Negatif gap tolerans dışındaysa veri/model hatası araştırılır, sessizce sıfıra kırpılmaz.

Bir sezgisel çözümün maliyetini MILP alt sınırıyla karşılaştırmak mümkündür **ancak model, amaç ağırlıkları, normalizasyon ve veri aynıysa**. LP alt sınırı sıfırsa sonuç hâlâ geçerli ama bilgi değeri zayıf olabilir. Amaç bileşeni bazında bir sınırı ağırlıklı toplam sınırı gibi kullanma.

## 5. Çözüm durumu ve başarısızlıkların raporlanması

| Durum sınıfı | Raporlama |
|---|---|
| Optimalite toleransları içinde kanıtlı | Amaç, bound, ham durum ve kullanılan toleranslar |
| Zaman aşımı + fizibil incumbent | Maliyet ve bound; “optimal” iddiası yok |
| Zaman aşımı + çözüm yok | “Fizibil çözüm bulunamadı”; “infeasible” iddiası yok |
| Kanıtlı infeasible | Solver kanıt durumu; model ve veri kontrolü |
| Model/çalıştırma hatası | Hata ayrı sınıf; kötü skorlu geçerli koşu gibi işlenmez |

Fizibilite oranının paydası tüm planlanmış koşuları kapsar; hata/timeout nedenleri ayrıca verilir. Sadece başarılı koşuların düşük ortalamasına bakıp yöntemi üstün ilan etme. Uygun olan bütün yöntemler için aynı instance'lar karşılaştırılır; fizibil koşullara koşullu kalite ayrı tabloda sunulur.

## 6. İstatistik ve görseller

SA için her instance'ta en iyi, medyan, ortalama, standart sapma, minimum/maksimum ve başarılı koşu sayısı ver. Yalnız en iyi seed'i seçme. Yeterli veri varsa medyan için bootstrap aralığı kullanılabilir; örnekleme birimini yaz. Aynı instance'ın 20 seed'i 20 bağımsız problem değildir.

Yöntemler arası genel karşılaştırma için önce instance başına özet çıkar; yöntemleri **aynı instance/hash üzerinde** eşleştirerek farkları hesapla, sonra bu farkları farklı instance'lar boyunca özetle. Farklı problem instance'larını birbirinin eşi sayma. Az sayıda gerçek instance varsa etki büyüklüğü ve tekil sonuçları göster; güçlü anlamlılık/genellenebilirlik iddiasından kaçın. Birçok yöntem/ayar testi yapılırsa çoklu karşılaştırma etkisi açıklanır.

Önerilen şekiller: zaman–maliyet eğrisi; boyuta ve sıkılığa göre fizibilite; incumbent–bound aralığı; oda/gün duyarlılığı; seçilmişse stres–adalet ödünleşimi. Farklı büyüklükteki ham amaçları aynı sütun grafiğinde doğrudan ortalama.

## 7. Duyarlılık ve ablation

Önerilen kontrollü varyasyonlar: bir açık oda ekle/çıkar, bir gün ekle/çıkar, kapasiteyi %10/%20 değiştir, $b_e\in\{1,2,3\}$, öğrenci stresi/oda maliyeti ağırlık oranları. Bunlar önerilen senaryolardır; kurumun gerçekçi bulduğu değişimler seçilmeli.

Tam optimumlar karşılaştırılırsa yeni ve isteğe bağlı bir oda eklemek, eski atamaların tümü geçerli kaldığı ve amaç değişmediği sürece minimum maliyeti artıramaz. Zaman sınırlı sezgisel/solver koşularında bulunan incumbent kötüleşebilir; bu matematiksel monotonluk ihlali değildir. Gün eklerken eski periyot indekslerini/cezaları değiştiriyorsan amaç aynı kalmamış olabilir; değişimi açıkla.

LP gölge fiyatını yeni odanın kesin tamsayılı değeri sayma: [Week 04, Slayt 14](../../docs/27G_CSE413_5013_Optimization_Theory_Week_04.pdf). Ayrık senaryoyu yeniden çöz. Ağırlık taraması yalnız ayrık problemin desteklenen Pareto noktalarını bulabilir; bütün Pareto cephesini garanti etmez. Bir hedefi optimize edip diğerine eşik koyan $\varepsilon$-constraint yaklaşımını ayrıca değerlendir.

Ablation örneği: SA tek-sınav taşıma; +takas; +Kempe; +oda onarımı. Her sürümün fizibilite politikası tutarlı olsun; oda onarımı yokken geçersiz çizelgeleri kabul eden sürümü hızlı diye ödüllendirme. Toplam değerlendirme sayısı ve onarım süresi de kaydedilir.

## 8. Yeniden üretim kaydı ve makale tablosu

Her koşu: `run_id`, veri/profil hash'i, yöntem, instance/algoritma seed'leri, tüm ağırlıklar, parametreler, Python/kütüphane/solver sürümleri, işletim sistemi/CPU/RAM, iş parçacığı sayısı, süreler, durum, validator çıktısı, bileşen puanları, bound, tolerans, çıktı hash'i. Başlatma komutu ve yapılandırma saklanır. Sürümler uygulama ortamında ölçülür; bugün varsayılıp sabitlenmez.

| Instance | Profil/hash | Yöntem/seed | Fizibil | $P/\lvert U\rvert$ | $W$ | Süre | $LB$ | Gap | Durum |
|---|---|---|---|---|---|---|---|---|---|
| Henüz deney yok | — | — | — | — | — | — | — | — | Plan |

Gerçek veri kamuya açılamıyorsa analiz komutları, sentetik demo, şema ve erişim sınırlaması yayımlanabilir; dışarıdaki okuyucunun gerçek veri sonuçlarını birebir yeniden üretemeyeceği açıkça yazılır. AI desteğinin veri/model/araştırma/kod üzerindeki kullanımı raporda beyan edilir.

## 9. Makaledeki bütün sonuçlara teslim bağlantısı

[Paylaşılan yönerge](project-requirements.md) makaledeki her sonucu üreten kodu zorunlu tutar. Bu yüzden her tablo, şekil ve Abstract/Conclusion dahil sayısal iddia; belirli `run_id` kümesi, veri/profil hash'i, yapılandırma, toplulaştırma kuralı ve üretim koduyla eşlenir. Ayrıntılı alanlar [makale ve teslim planındadır](paper-and-delivery-plan.md). Makale çizimindeki veya grafik özetteki sayılar elle ayrı tutulmaz.

İki yol test edilir: gerçek girdilerden bütün deneyleri yeniden hesaplamak ve dondurulmuş sonuçlardan tabloları/şekilleri yeniden üretmek. İkinci yol birincinin yerine geçmez. GitHub yalnız isteğe bağlı barındırmadır. Gerçek veri halka açılamıyorsa değerlendiricinin yetkili erişimi veya kabul edilen alternatif teslim yolu netleştirilmelidir; sentetik demo tek başına gerçek veri sonuçlarının yeniden üretimini karşılamaz.

Sonuçlar gelmeden iddia kaydı yalnız soru/ölçüt/üretim bağı taşır; hayali yüzde veya skorla doldurulmaz. Toplam sayfa bütçesinde tüm deneyleri göstermek mümkün değilse ana sonuç seti makalede, eksiksiz koşu kayıtları kod paketinde tutulur; seçme ölçütü önceden tanımlanır.

## Cross-Links

- [Teslim gereksinimleri](project-requirements.md)
- [Makale/kod/grafik özet planı](paper-and-delivery-plan.md)

- [Proje başlangıç sayfası](exam-timetabling-project.md)
- [Veri sözleşmesi](data-and-benchmarks.md)
- [Matematiksel model](mathematical-model.md)
- [Algoritmalar ve validator](algorithms-and-validation.md)
- [Araştırma fikirleri](research-ideas-and-decisions.md)
- [Duyarlılık kuramı](../concepts/duality-and-sensitivity.md)

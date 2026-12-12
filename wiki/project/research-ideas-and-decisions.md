---
title: Araştırma fikirleri ve açık proje kararları
category: project
sources:
  - wiki/project/project-requirements.md
  - https://www.sciencedirect.com/science/article/pii/S1568494617300418
  - https://link.springer.com/article/10.1007/s10951-024-00815-y
  - https://help.unitime.org/examination-timetabling
  - https://www.graham-kendall.com/papers/siewetal2024a.pdf
updated: 2026-12-10
tags: [research-ideas, fairness, robustness, rescheduling, matheuristics, decisions]
---

# Projeye değer katabilecek fikirler

> **Kanıt düzeyi:** Bunlar araştırma önerileri ve sınanabilir hipotezlerdir; yenilik, üstünlük veya deneysel başarı kanıtı değildir. Kullanıcı gerçek veri bulunduğunu bildirdi; verinin kurallara eşlenmesi henüz yapılmadı.

## 1. Önerilen öncelik

Önce güvenilir üçlü karşılaştırmayı tamamla: Greedy, MILP, Greedy+SA. Sonra **tek bir ana genişletme** seç. Önerim, gerçek kurumsal değeri ve ölçülebilirliği nedeniyle **az değişiklikle yeniden çizelgeleme**; öğrenci kayıtları temizse **adalet analizi** ikinci seçenek. [En fazla 10 sayfalık makale şartı](project-requirements.md) dikkate alındığında tek ana katkı, eksiksiz deney ve açık sınırlamalar daha yönetilebilir bir kapsamdır. Aynı projede SA/GA/PSO/ABC, derin öğrenme, tam ITC uyumu ve gözetmen atamasını birlikte hedeflemek açıklama ve doğrulama yükünü artırır.

| Fikir | Gereken veri | Katkı | Göreli ek yük | Öneri |
|---|---|---|---|---|
| Az değişiklikle onarım | Eski fizibil çizelge + oda/periyot iptali | Yayınlanmış programı koruma | Orta | İlk genişletme adayı |
| Öğrenci adaleti | Anonim bireysel sınav kayıtları | Ortalamanın gizlediği ağır yükü görme | Orta | En güçlü analiz adayı |
| MILP ile yerel oda/periyot onarımı | Temel model ve MILP | SA ile kesin alt problem birleştirme | Orta–yüksek | Temel SA sonrası |
| Kapasite belirsizliği | Katılım tahmini veya stres senaryosu | Artışa dayanıklılık | Orta–yüksek | Gerçek ihtiyaç varsa |
| Açıklanabilir fizibilite raporu | Veri kontrolleri ve kural kimlikleri | Planlayıcının hatayı bulması | Düşük–orta | Çekirdek sistemde ön kontroller |

Bu yükler süre tahmini değildir; ekip büyüklüğü ve mevcut kod bilinmiyor.

## 2. Az değişiklikle yeniden çizelgeleme

**Soru:** Bir derslik kapandığında, eski programı mümkün olduğunca koruyarak tekrar fizibil çözüm bulunabilir mi?

Başlangıç çizelgesi $t_e^0$ ve oda kümesi $R_e^0$ olsun. Zamanı değişen sınav göstergesi:

$$m_e=1-x_{e,t_e^0},\qquad \min\sum_em_e.$$

Yeni durumda hard constraints kesin korunur. Önce değişen sınav sayısını azalt, sonra eşit sayıda değişiklik altında stres/oda maliyetini azalt. Yalnız oda kümesi değişimini ölçmek için $a_{er}=\sum_ty_{ert}$ tanımla; $\sum_{e,r}|a_{er}-a_{er}^0|$ doğrusal mutlak değer yardımcılarıyla ölçülebilir. Bu, eklenen/çıkarılan oda üyeliklerinin sayısıdır; **değişen sınav sayısı** değildir. $\sum_{e,r,t}|y_{ert}-y_{ert}^0|$ ise oda–periyot ataması değişimini ölçer: aynı odayla yalnız zaman taşıması bile iki fark üretir. Eski periyot yeni takvimden çıkarıldıysa $m_e=1$ sabitlenir.

**Deney:** Önceden fizibil çizelgeden bir oda–periyot veya oda–gün kapat; sıfırdan çözüm ile yeniden onarımı aynı toplam bütçeyle karşılaştır. Değişen sınav sayısı, etkilenen öğrenci sayısı, stres artışı ve onarım süresini raporla. Hiç çözüm yoksa olayı başarısızlık olarak kaydet; kapatmanın her zaman onarılabilir olduğunu varsayma.

**Başarı ölçütü:** Önceden belirlenen bozunum setinde daha az değişiklik, kabul edilen stres eşiği ve fizibilite. Eşik veri pilotunda seçilip test öncesi dondurulur. UniTime'da minimal perturbation/başlangıç atamasına bağlı ceza bulunur; dolayısıyla fikir tek başına yeni değildir. [UniTime sınav modeli](https://help.unitime.org/examination-timetabling).

## 3. Ortalama yerine öğrenci yükünün dağılımı

Öğrenci $u$ için aynı Carter tipi fonksiyonla:

$$p_u=\sum_{i<j:\ i,j\in E_u}h(|t_i-t_j|),\qquad \sum_up_u=P.$$

Son eşitlik, $K$ ile hesaplanan toplam puan için bağımsız tutarlılık kontrolüdür. Tek sınavı olan öğrenci için $p_u=0$. Toplamı minimize etmek, her öğrencinin yükünü eşitlemez.

**İlk analiz:** $\max_up_u$, medyan, üst yüzdelik ve öğrenci başına günlük sınav sayısı. Farklı sayıda sınava giren öğrencilerin ham cezaları doğrudan aynı yük fırsatını temsil etmez; sınıf/kohort veya benzer sınav sayısına göre dağılımı ayrıca göster. Kohort büyüklüklerini açıkla.

**Optimizasyon genişletmesi:** $F\ge p_u$ bütün öğrenciler için; $F$'yi azalt. Yakınlık göstergeleri doğrusal [model](mathematical-model.md) üzerinden geldiğinde bu minimax genişletme doğrusal kalır. Temel stres optimumu biliniyorsa $P\le(1+\varepsilon)P^*$ ile adalet iyileştirmesi yap. $P^*$ yalnız incumbent ise eşiği “kanıtlı optimuma göre” diye tanımlama. $P^*=0$ olduğunda çarpanlı bütçe gevşeme sağlamaz; gerekirse önceden seçilmiş eklemeli bütçe kullan.

**Hipotez:** Küçük ortalama maliyet artışıyla en ağır yük azaltılabilir; sonuç veri ve kısıtlara bağlıdır. [Muklason vd. (2017)](https://www.sciencedirect.com/science/article/pii/S1568494617300418) öğrenci tercihleri ve adalet için çok amaçlı sınav modellerini ele alır. Bu çalışma bizim özel minimax tanımımızın veya sayısal eşiklerimizin kaynağı değildir; bunlar proje önerisidir.

## 4. MILP destekli yerel arama

SA'de yüksek ceza yaratan bir sınav kümesi veya iki–üç periyot seç; dışarıdaki atamaları sabitle; içeriyi kısa süreli MILP ile iyileştir. Sınırdaki öğrenci/personel çatışmaları, sabit odalar ve pencere dışındaki sınavlarla yakınlık cezası alt problemde korunmalı. Sadece pencere içi maliyete bakmak toplam maliyeti kötüleştirebilir.

**Deney:** Aynı başlangıçtan SA ile SA+yerel MILP; toplam süre aynı, alt problem kurma/çözme süresi dahil. MILP çağrı sıklığı ve pencere boyutu doğrulama verisinde seçilir. Başlangıç çözümü her çağrıda geçerli incumbent olarak korunur. Matheuristic ve hibrit yöntemler literatürde bilinen ailelerdir; “ilk hibrit çözüm” iddiası kurulmaz. [Siew vd. (2024)](https://www.graham-kendall.com/papers/siewetal2024a.pdf).

## 5. Belirsiz katılım veya kapasite tamponu

Kayıt sayısı kesin değilse senaryo $\omega$ için $n_e^{(\omega)}$ tanımlanabilir. Tüm seçilmiş senaryolarda aynı oda tahsisini fizibil istemek:

$$\sum_rC_ry_{ert}\ge n_e^{(\omega)}x_{et}\qquad\forall e,t,\omega.$$

Yalnız bağımsız sınav büyüklüğü belirsizse ve diğer kararlar aynıysa bu yaklaşım her sınav için senaryo maksimumunu kullanmaya eşdeğerdir; karmaşık stokastik yöntem gibi sunma. Gelecekte yeni ortak öğrenciler oluşması **yeni çatışma kenarları** da yaratabilir; koltuk tamponu bunu çözmez.

**Deney:** Nominal çözüm ve tamponlu çözümü, optimizasyonda kullanılmamış bozulma senaryolarında değerlendir. Kapasite aşımı, yeniden atama ihtiyacı ve nominal maliyet artışını raporla. Rastgele +%10/+%20 senaryolar gerçek olasılık dağılımı değilse “olasılık garantisi” çıkarma.

[Bassimir ve Wanka (çevrimiçi 2024; cilt yılı 2025)](https://link.springer.com/article/10.1007/s10951-024-00815-y) kayıt belirsizliğinde dayanıklı sınav çizelgelerini inceler. Bizim basit kapasite tamponu önerimiz onların bütün modelini tekrar etmez.

## 6. Açıklanabilir “neden yerleşmiyor?” raporu

Ön kontroller örneğin “E17'nin uygun olduğu tek periyotta, en fazla iki uyumlu odanın toplam kapasitesi 90; ihtiyaç 110” diye somut neden verebilir. Bunlar anlaşılır ve doğrulanabilir sertifikalardır. Kontrollerden geçmek fizibiliteyi kanıtlamaz. Solver'ın desteklediği IIS/conflict-refinement ayrı bir ileri özelliktir; solver desteği görülmeden varmış gibi tasarlanmaz.

## 7. Kurum verisinde cevaplanacak kararlar

| Karar | Geçici öneri | Neden veriyle teyit edilmeli? |
|---|---|---|
| Sınav bölünebilir mi, en çok kaç oda? | Sınav başına açık `max_rooms` | Kapasite ve gözetmen ihtiyacını değiştirir |
| Aynı odada farklı sınav olabilir mi? | İlk sürümde hayır | ITC uyumu ve işletim kuralı farklılaşır |
| Öğretim elemanı mı gözetmen mi? | Sabit sınav personeli çakışması | Tam gözetmen ataması ek problem |
| Süreler periyot içinde mi bitiyor? | Tek periyotluk model | Taşan sınavlar zaman örtüşmesi modeli ister |
| Günlük sınav üst sınırı hard mı soft mu? | Önce ölçüt, sonra kurum kararı | Fazla sıkı kural fizibiliteyi yok edebilir |
| Teslim biçiminin kalan ayrıntıları neler? | [Üç teslim kesin](project-requirements.md); bölüm iskeleti öneri, GitHub isteğe bağlı | Tarih, özel IEEE şablonu ve grafik özetin boyut/türü belirtilmedi |
| Gerçek veri ve çıktılar paylaşılabilir mi? | Yetki ve erişim koşulunu kaydet | Yeniden üretim paketinin kapsamını belirler |

Bu kararlar araştırmaya devam etmeyi engellemez; kurum modeli uygulamaya alınmadan önce netleşmelidir. Özgün katkı iddiası ancak seçilen özel problem, literatür taraması ve deneyler birlikte incelendikten sonra yazılır.

## 8. Yeni dar deney: kabul edilen stres karşılığında kaç oda kullanımı?

**Soru:** Öğrenci yakınlık cezası için kurumun kabul edeceği bir üst sınır koyarsak, kullanılan oda–periyot sayısını ne kadar azaltabiliriz?

Fizibil bir referans çizelgenin ham yakınlık cezası $P_{ref}$ ve izin verilen ek stres $\Delta\ge0$ olsun. [Temel modelin](mathematical-model.md) hard constraints'i altında:

$$\min M=\sum_{e,r,t}y_{ert}\qquad\text{s.t.}\qquad P\le P_{ref}+\Delta.$$

Bu, rastgele ağırlık seçmek yerine açık bir hizmet düzeyi eşiği koyan kendi deney tasarımı önerimizdir. Referansın optimal olması gerekmez; optimal değilse “optimumdan yalnız şu kadar sapma” iddiası kurulmaz. $\Delta$ değerleri doğrulama verisinde/kurum tercihiyle önceden seçilir; sayısal eşik henüz belirlenmedi.

**Uygunluk kontrolü:** Her sınav için tam bir oda zorunluysa tüm fizibil çözümlerde $M=|E|$ sabittir; bu hedefte tasarruf araştırmak anlamlı değildir. Temel modelde her sınav en az bir oda istediği için genel alt sınır $M\ge|E|$'dir. Belirli stres eşiğinde fizibil bir çözüm $M=|E|$ bulursa o eşik için oda–periyot minimumu zaten kanıtlanır. Çoklu oda izni tek başına farklı $M$ değerlerinin mümkün olduğunu garanti etmez; pilotta oda bölünmesi ve kapasite/müsaitlik yapısının gerçek bir ödünleşim yarattığını kontrol et. Hedef sabitse bu deney yerine onarım/adalet veya aşağıdaki fiziksel oda sayısı hedefi seçilir.

**Deney:** Aynı instance, takvim ve hard constraints için artan eşiklerde $M$, gerçek $P$, boş koltuk, fizibilite, süre ve varsa $M$ amacına ait alt sınırı raporla. Temel çözümün $P$ alt sınırı bu yeni $M$ amacının optimalite sınırı değildir. Gerçek optimumlar elde edilirse eşik gevşedikçe en iyi $M$ artamaz; zaman sınırlı koşuların bulunan incumbent'ları bu düzeni izlemek zorunda değildir.

**Ölçülen kaynak:** $M$ fiziksel farklı derslik sayısını veya bina işletim maliyetini değil, **oda–periyot kullanımını** sayar. Fiziksel farklı oda sayısı istenirse $v_r\in\{0,1\}$, $y_{ert}\le v_r$ ve $\min\sum_rv_r$ ile başka bir amaç tanımlanır; ikisi aynı metrik gibi sunulmaz.

**Makale/grafik özet katkısı:** Yalnız ölçüldükten sonra “hangi stres eşiğinde bulunan fizibil çizelge kaç oda–periyot kullandı?” grafiği çizilebilir. “En az gereken” veya “minimum kullanım” ifadesi ancak ilgili $M$ amacının optimumu kanıtlandıysa kullanılır; aksi halde incumbent ve varsa alt sınır aralığı gösterilir. [Teslim planındaki](paper-and-delivery-plan.md) F2 için alternatif bir odak olabilir; onarım ve adalet deneylerinin tamamına ek zorunluluk değildir. Yöntem genel $\varepsilon$-constraint fikrine dayanır; yeni bir optimizasyon algoritması olduğu iddia edilmez.

## Cross-Links

- [Yönerge ve dört yetkinlik](project-requirements.md)
- [10 sayfalık makale ve teslim tasarımı](paper-and-delivery-plan.md)

- [Proje başlangıç sayfası](exam-timetabling-project.md)
- [Gerçek veri sözleşmesi](data-and-benchmarks.md)
- [Matematiksel model](mathematical-model.md)
- [Algoritma tasarımı](algorithms-and-validation.md)
- [Deney protokolü](experimental-protocol.md)
- [Literatür haritası](similar-problems-and-literature.md)

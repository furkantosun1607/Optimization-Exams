---
title: Gerçek veri sözleşmesi ve benchmark profilleri
category: project
sources:
  - wiki/project/project-requirements.md
  - https://people.cs.nott.ac.uk/pszrq/data.htm
  - https://www.eeecs.qub.ac.uk/itc2007/examtrack/exam_track_index_files/Inputformat.htm
  - https://muller.unitime.org/itc2007.pdf
  - https://help.unitime.org/examination-timetabling
updated: 2026-12-10
tags: [data-contract, real-data, carter, itc-2007, reproducibility]
---

# Veri sözleşmesi ve karşılaştırılabilir benchmark

> **Kullanıcı bilgisi, 2026-12-10:** Gerçek öğrenci–ders verisi ve derslik kapasiteleri mevcut. Bu oturumda bu dosyalar açılmadı; sütunları, kalitesi ve paylaşım koşulları henüz doğrulanmadı. Aşağıdaki şema öneridir.

## 1. Üç deney profili

| Profil | Kural ve amaç | Geçerli karşılaştırma |
|---|---|---|
| `carter_original` | Öğrenci çatışmasız periyot ataması, odasız; normalize yakınlık puanı | Aynı veri sürümü, periyot sayısı ve resmi puanlama ile Carter çalışmaları |
| `institution_split_exclusive` | Gerçek oda müsaitliği ve sınav kapasitesi; sınav bölünebilir, oda paylaşılamaz | Bu projedeki bütün yöntemler aynı veri ve [modelle](mathematical-model.md) |
| `itc2007_official` | Tek oda/sınav, paylaşımlı oda kapasitesi, süre ve ek kurallar; resmi çok bileşenli puan | Ancak bütün resmi kurallar ve puanlama uygulanıp doğrulandıktan sonra ITC sonuçları |

Öncelik gerçek kurum verisi ve küçük sentetik doğrulama örnekleridir. Carter, periyot ataması modülünü ayrıca değerlendirmek için uygundur. Tam ITC uyumu ilk sürüm zorunluluğu değildir. Carter verisine kendi odalarımızı eklersek bu **türetilmiş bir kapasite deneyi** olur; orijinal benchmark sonucu sayılmaz.

[Nottingham veri kataloğu](https://people.cs.nott.ac.uk/pszrq/data.htm), Carter örneklerinin farklı sürümleri ve yinelenen kayıt düzeltmeleri konusunda uyarır. Bir dosya adının aynı olması verinin aynı olduğunu kanıtlamaz. [ITC girdi tanımı](https://www.eeecs.qub.ac.uk/itc2007/examtrack/exam_track_index_files/Inputformat.htm) kimlik, süre ve ek kural alanlarını açıklar; oda paylaşımı ayrımı ayrıca [Müller §2.1](https://muller.unitime.org/itc2007.pdf) ile doğrulanmıştır.

## 2. Gerçek veri için önerilen mantıksal tablolar

Bu tablolar gelecekteki proje veri katmanını tarif eder; ham dosyalar `docs/` altında ise yerinde kalır. Temizlenmiş/türetilmiş veriler için ayrı bir proje veri dizini uygulama aşamasında belirlenir.

| Tablo | Zorunlu alanlar | Önemli anlam |
|---|---|---|
| `exams` | `exam_id`, `duration_minutes`, `max_rooms` | Ders ile sınav aynı varlık olmayabilir; ortak sınav/şube eşlemesi açık olmalı |
| `enrollments` | `student_key`, `exam_id` | Her öğrenci–sınav çifti tekil; ad, e-posta ve öğrenci numarası solver'a gerekmez |
| `rooms` | `room_id`, `exam_capacity` | Sınav yerleşimi kapasitesi; normal ders kapasitesinden ayrı |
| `periods` | `period_id`, `date`, `start_time`, `duration_minutes` | Açık kronolojik sıra ve Europe/Istanbul yerel saatleri; kapalı günler periyot değildir |
| `exam_availability` | `exam_id`, `period_id`, `allowed` | Yok satırın anlamı manifestte belirlenir; öneri: tam uygunluk matrisi |
| `room_availability` | `room_id`, `period_id`, `allowed` | Kapalı derslik kapasite toplamına katılmaz |
| `exam_staff` | `exam_id`, `staff_key` | Yalnız gerçekten eşzamanlı bulunması gereken kişileri çatışmaya dönüştür |
| `room_compatibility` | `exam_id`, `room_id`, `allowed` | Laboratuvar, ekipman veya diğer sınav koşulları |
| `fixed_assignments` | `exam_id`, `period_id` | Kurumun değiştirilmemesini istediği atamalar; boş olabilir |

İsteğe bağlı `cohort_id`, `building_id`, `period_penalty` alanları yalnız karşılık gelen deney/amaç tanımlıysa kullanılır. Öğrenci düzeyinde erişilebilirlik ihtiyacı varsa yalnız oda uyumluluğu toplamıyla yetinilmez; [modelin genişletilmesi](mathematical-model.md) gerekir.

**Takma kimliklendirme akışı:** Veri sorumlusu aynı kişiye dosyalar arasında aynı rastgele `student_key` verir; geri eşleme anahtarı araştırma deposuna girmez. Geri eşleme tutulduğu için bu işlem tam anonimleştirme olarak adlandırılmaz. Anahtarsız öğrenci numarası hash'i de tek başına anonimlik garantisi sayılmaz. Kamuya açılacak yeniden üretim paketi için sentetik örnekler ve çalıştırma yönergeleri kullanılabilir; gerçek veri erişimine ilişkin fiili kurum izni ayrıca kayıtlı tutulur. Bunlar veri işleme tasarımı önerileridir, hukuki değerlendirme değildir.

## 3. Kayıt ve çatışma türetimi

Önce aynı öğrenci–sınav çiftindeki tekrarları tespit et. Tekilleştirme yapılacaksa kaç kayıt çıkarıldığı ve nedeninin manifestte kaydı olsun; bilinmeyen sınav kimliklerini sessizce düşürme. Sıfır katılımcılı sınavın iptali veya korunması kurum kararıdır; temel model pozitif katılım bekler.

$a_{ue}=1$ öğrenci $u$ sınav $e$'ye kayıtlıysa:

$$n_e=\sum_ua_{ue},\qquad K_{ij}=\sum_ua_{ui}a_{uj}\ (i\ne j),\qquad K_{ii}=0.$$

İç temsil seyrek olabilir. $K$ simetrik, tamsayılı ve negatif olmayan olmalı; $K_{ij}\le\min(n_i,n_j)$. Basit yönsüz grafik için yoğunluk tanımı:

$$\rho=\frac{2|G|}{|E|(|E|-1)}\quad(|E|>1),$$

$|E|\le1$ için $\rho=0$ konvansiyonunu kaydet. Başka yayınlar diyagonal dahil farklı payda kullanabilir; karşılaştırma öncesi tanımı kontrol et. Yalnız $K$ matrisi bireysel günlük sınav yükü veya öğrenci adaleti için yeterli değildir; bunun için $E_u$ kayıtları da tutulur.

## 4. Takvim ve çakışma denetimi

- Periyotlar tarih ve başlangıç zamanına göre sıralanır; `period_id` alfabetik sıra kabul edilmez.
- Temel model için periyot zaman aralıkları birbiriyle örtüşmemeli. Örtüşen dönemleri farklı indeks yaparak çakışmayı gizleme.
- Gün başına sabit periyot sayısı zorunlu değildir; hafta sonu ve kapalı aralıklar açık takvimle temsil edilir.
- “Ardışık periyot”, “aynı gün” ve “24 saatten az ara” farklı predikatlardır. Carter puanı birincisinin indeks uzaklığını kullanır; kurum cezası başka olabilir.
- Müsaitlik dosyasında eksik, `false` ve bilinmeyen değerler ayrılır. Çıkarım yapıldıysa veri varsayımı olarak yazılır.

## 5. Ucuz ön kontroller: gerekli, genellikle yeterli değil

| Kontrol | Başarısızsa anlamı |
|---|---|
| Her sınavın en az bir uygun periyodu var mı? | Boşsa model uygunsuzdur |
| Her sınav için bir uygun periyotta en çok $b_e$ uyumlu odanın toplam kapasitesi yeterli mi? | Hiçbir periyotta yetmiyorsa model uygunsuzdur |
| Bulunmuş bir çatışma clique'i $\lvert T\rvert$'den büyük mü? | O kadar periyoda sığamaz; maksimum clique'i bulmak şart değildir |
| Sabit sınavlar aynı öğrenci/personelle aynı anda mı? | Sabit kurallar çelişkilidir |
| Toplam $\sum_en_e$, bütün açık oda–periyot kapasitelerini aşıyor mu? | Tek periyotluk temel model için kapasite yetersizdir |

Son kontrolü geçmek fizibilite kanıtı değildir: kapasite yanlış günlerde veya uyumsuz odalarda olabilir. Öğrenci başına sınav sayısı da kullanılan clique alt sınırlarından biridir.

## 6. Veri manifesti

Her instance için şu alanları kaydet: `instance_id`, `profile`, `source_url_or_owner`, `source_version`, `access_date`, `raw_sha256`, `derived_sha256`, `preprocessing_version`, `counts`, `deduplication_log`, `period_order`, `capacity_definition`, `assumptions`, `sharing_permission`.

Birden fazla girdi dosyası varsa her birinin hash'i ve dosya sıralaması tutulur. Türetilmiş çatışma matrisinin hash'i de farklı temizleme adımlarının sessizce sonuç değiştirmesini görünür yapar. Öğrenci isimleri veya geri eşleme anahtarı manifeste yazılmaz.

[Proje yönergesindeki](project-requirements.md) tüm makale sonuçlarını üreten kod şartı için yalnız anonim/sentetik örnek sunmak yeterli değildir. Gerçek veriden raporlanan sonuçların da yetkili değerlendirici tarafından üretilebileceği bir erişim yolu planlanmalı. Halka açık depo zorunlu olmadığı için özel veri erişimi ile paylaşılabilir kod ayrılabilir; kabul edilen erişim düzeni kesinleşmeden gerçek veri deneyleri “teslime hazır” sayılmaz. [Teslim planı](paper-and-delivery-plan.md) bunu sonuç/iddia kaydıyla bağlar.

## 7. Sentetik veri: üç boyuttan fazlasını kontrol et

Başlangıç boyut önerileri: 20/50/120 sınav. Ayrıca öğrenci başına ders sayısı, seçmeli ders karışımı, $\rho$, oda kapasitesi/sınav büyüklüğü oranı, müsaitlik sıkılığı ve $b_e$ dağılımı değiştirilmelidir. Bağımsız rastgele kenar üretip bunu “gerçekçi öğrenci kaydı” diye sunma; grafiği öğrenci–sınav kayıtlarından türet.

İki sınıf üretim önerilir: bilinen fizibil bir çizelgeden türetilen **garantili fizibil** instance'lar ve fizibilitesi bilinmeyen stres instance'ları. İlki yöntemin uygunsuzluk aramasına takılmasını azaltır ama üretimdeki yapısal kolaylığı deney sınırlaması olarak açıklamak gerekir. Instance seed'i ile algoritma seed'i ayrı kaydedilir.

## Cross-Links

- [Teslim gereksinimleri](project-requirements.md)
- [Makale ve yeniden üretim paketi](paper-and-delivery-plan.md)

- [Proje başlangıç sayfası](exam-timetabling-project.md)
- [Akdeniz CSE sınav kataloğu (`docs/CSE-TR (1).xlsx` — 30 ders, 12 sınıf)](akdeniz-exam-catalog.md)
- [Matematiksel model](mathematical-model.md)
- [Algoritma ve doğrulama tasarımı](algorithms-and-validation.md)
- [Deney protokolü](experimental-protocol.md)
- [Literatür ve kaynak kayıtları](similar-problems-and-literature.md)

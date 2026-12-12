# Optimization Theory Wiki — Activity Log

> Append-only chronological audit trail (Andrej Karpathy LLM Wiki pattern).  
> Format: `## [YYYY-MM-DD] <ingest|query|lint> | <short description>`

## [2026-12-10] ingest | Initial full ingest of docs/ (11 raw course files)
- **Raw sources processed (read-only in `docs/`):**
  - `27G_CSE413_5013_Optimization_Theory_Syllabus.pdf`
  - `27G_CSE413_5013_Optimization_Theory_Week_01.pdf`
  - `27G_CSE413_5013_Optimization_Theory_Week_02.pdf`
  - `27G_CSE413_5013_Optimization_Theory_Week_03.pdf`
  - `27G_CSE413_5013_Optimization_Theory_Week_04.pdf`
  - `27G_CSE413_5013_OptimizationTheory_Week05.pdf`
  - `27G_CSE413_5013_OptimizationTheory_Week06.pdf`
  - `27G_CSE413_5013_OptimizationTheory_Lab01.ipynb`
  - `27G_CSE413_5013_OptimizationTheory_Lab02.ipynb`
  - `midterm.docx`
  - `theory.docx`
- **Wiki artifacts created:**
  - `AGENTS.md`, `index.md`, `log.md`
  - `wiki/course-overview.md`
  - `wiki/concepts/problem-formulation-and-taxonomy.md`
  - `wiki/concepts/calculus-curvature-and-convexity.md`
  - `wiki/concepts/numerical-reality.md`
  - `wiki/concepts/linear-programming-and-simplex.md`
  - `wiki/concepts/duality-and-sensitivity.md`
  - `wiki/concepts/unconstrained-optimization.md`
  - `wiki/labs-and-exam/labs-summary.md`
  - `wiki/labs-and-exam/midterm-prep.md`

## [2026-12-10] query | Synthesized IEEE Term Project Blueprint (Exam Room-Date-Time-Slot Optimization)
- Created `wiki/project/exam-timetabling-project.md` mapping Weeks 1–6 (and upcoming Weeks 12 & 14) to a linearized MILP + Simulated Annealing + Greedy DSATUR study for the IEEE term project.
- Updated `index.md` to route directly to the project blueprint.

## [2026-12-10] lint | Verified 13 markdown files: 0 broken links, 0 orphan pages, 11 raw docs untouched

## [2026-12-10] query | Added mandatory superpowers workflow to AGENTS.md & created similar-problems-and-literature.md
- Updated `AGENTS.md` with Section 4 making `superpowers` skills mandatory (`using-superpowers`, `brainstorming`, `writing-plans`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `requesting-code-review`, etc.).
- Created `wiki/project/similar-problems-and-literature.md` mapping educational timetabling (Carter/Toronto, ITC-2007, UCTP, HSTT, Proctor Rostering), CE isomorphs (Task Scheduling, Register Allocation, FAP, Cloud VM Packing), and OR siblings (Airport Gate Assignment, OR Scheduling, Nurse Rostering, Sports Timetabling), plus Section II Related Work synthesis.
- Cross-linked from `wiki/project/exam-timetabling-project.md` and `index.md`.

## [2026-12-10] lint | Verified 14 markdown files: 0 broken links, 0 orphan pages

## [2026-12-10] query | Proje odaklı wiki denetimi, araştırma ve genişletme
- Wiki 11 sayfadan 19 sayfaya genişletildi; proje rehberi Türkçe bir başlangıç merkezine, index.md görev bazlı yönlendirme kataloğuna dönüştürüldü.
- Yeni sayfalar: mathematical-model.md, data-and-benchmarks.md, algorithms-and-validation.md, experimental-protocol.md, research-ideas-and-decisions.md, wiki-audit.md, wiki-improvement-plan.md ve concepts/integer-programming-and-bounds.md.
- Carter/ITC puanlama ve oda politikası ayrımı, yakınlık cezasının iki zaman sırası, bölünmüş sınav kapasitesi/boş koltuk hesabı, tek periyot süre varsayımı ve Kempe hamlesi sonrası oda onarımı düzeltildi.
- Gerçek verinin mevcut olduğu kullanıcı tarafından bildirildi; dosyalar incelenmeden takma kimliklendirme, veri sözleşmesi, sınav kapasitesi, müsaitlik ve manifest tasarımı eklendi.
- Yedi izlenebilir literatür kaydı; benchmark, solver belgeleri, 2024 yöntem taraması, öğrenci adaleti ve 2025 dayanıklılık çalışması incelendi. Doğrudan erişilemeyen rapor ve özet düzeyinde incelenen yayınlar açıkça işaretlendi.
- Müfredatın doğruladığı %30 proje ve 15 dakika sunum/canlı demo korundu. Yerel kaynakta doğrulanmayan IEEE/10 sayfa/GitHub/grafik özet şartları öneri olarak ayrıldı; Week 15 teslim tarihi iddiası kaldırıldı.
- Kuramda koşul sayısı, PD/PSD ve Sylvester, konveks optimumun varlığı/tekliği, Simplex başlangıcı/dejenerasyon, Newton/BFGS ve complex-step koşulları açıklaştırıldı.
- Yeni fikirler deney önerileri olarak kaydedildi: az değişiklikle yeniden çizelgeleme, öğrenci minimax adaleti, yerel MILP onarımı ve kapasite belirsizliği. Özgünlük veya üstünlük iddiası kurulmadı.
- Bağımsız içerik incelemesi yapıldı; tablo biçimi, istatistikte aynı instance eşlemesi, oda/zaman değişimi ayrımı ve diğer doğruluk bulguları giderildi.
- Tarihsel günlük kayıtları korunmuştur; önceki kayıtlardaki teslim/formülasyon iddialarının güncel düzeltmeleri wiki-audit.md ve güncel proje sayfalarında yer alır. Solver veya benchmark yazılımı bu çalışmada uygulanmadı. AI desteği kullanımı rapora aktarılırsa beyan edilmelidir.

## [2026-12-10] lint | 19 wiki sayfası, 201 yerel bağlantı ve matematik örnekleri
- Katalog + wiki üzerinde 201 yerel bağlantı kontrol edildi: 0 kırık bağlantı, 0 orphan sayfa; 19/19 YAML üstbilgisi ve Cross-Links geçerli.
- Markdown tablo hücreleri, kod/display-math blokları ve Türkçe karakter bütünlüğü kontrol edildi. 17 benzersiz dış URL kataloglandı; bütün dış URL'lerin sürekli erişimi doğrulanmış sayılmaz.
- Yakınlık doğrusal gösterimi 56 sıralı atamada, öğrenci/çift puanı eşitliği 120 fizibil atamada doğrulandı; eski tek yönlü gösterimin 25 karşı örneği bulundu.
- Bölünmüş sınav örneği 20 boş koltuk verdi. SciPy/HiGHS ile iki odalı oda-sayısı örneğinde LP alt sınırı 5/3, IP optimumu 2 doğrulandı; clique/PSD karşı örnekleri, 64 grafik indirgeme inşası, oda-only/oda-periyot değişimi ve gradient-check örnekleri geçti.
- docs/ altındaki 11 ham dosyanın SHA-256 değerleri başlangıçla birebir aynı; dosya eklenmedi, silinmedi veya taşınmadı.
- Kontroller belge ve küçük örnekler içindir; gelecekteki solver'ın veya henüz yapılmamış deneylerin çalıştığı iddia edilmez.

## [2026-12-10] query | Kullanıcının paylaştığı proje yönergesiyle teslim gereksinimlerinin tamamlanması
- Kullanıcının paylaştığı İngilizce yönerge wiki/project/project-requirements.md içinde kaynağı belirtilerek korundu; bu sohbet kaynağı PDF ingest'i gibi gösterilmedi.
- Üç zorunlu teslim doğrulandı: IEEE biçiminde en fazla 10 sayfa makale, makaledeki her sonucu üreten kod ve grafik özet. GitHub isteğe bağlı; Abstract 150–250 kelime/Index Terms ve I–VII/References bölüm yapısı öneri olarak korundu.
- Yeni paper-and-delivery-plan.md: dört yetkinlik için kanıtlar, 9,5 sayfa + 0,5 rezerv, sonuç/iddia üretim kaydı, tam deney ve rapor üretim yolları, gerçek veri değerlendirme erişimi, grafik özet brifi ve henüz tamamlanmamış teslim kontrol listesi.
- Proje rehberi, ders özeti, veri sözleşmesi, deney protokolü, fikirler, katalog, denetim ve çalışma planı yeni kaynakla tutarlı güncellendi. Tarihsel günlük ve ilk tur kanıt sınırları korunarak yeni teyit bilgisi eklendi.
- Yeni dar deney önerisi: kabul edilen öğrenci stres eşiği altında oda–periyot kullanımını minimize etmek; fiziksel farklı oda sayısından ve stres amacının alt sınırından ayrıldı. Tek-oda kuralında hedefin sabitliği için uygunluk kontrolü eklendi.
- IEEE resmi şablon/authoring sayfaları kontrol edildi. Belirli şablon, yayın başvurusu, grafik dosya boyutu veya DPI zorunluluğu uydurulmadı.
- Bağımsız içerik incelemesinde teslim ayrımı ve sayfa toplamı uygun bulundu. Optimalite kanıtı olmadan kaynak kullanımına gerekli minimum denmemesi ve sabit hedefte deney yapılmaması bulguları giderildi.
- Makale, solver/deney kodu ve grafik özetin kendisi bu wiki çalışmasında üretilmedi. Yeni sayfalar uygulama ve teslim planıdır; sonraki kod/rapor çalışmasında AI desteği beyan edilmelidir.

## [2026-12-10] lint | Yönerge uyumu sonrası 21 wiki sayfası ve 256 yerel bağlantı
- Katalog ve tüm wiki sayfalarında 256 yerel bağlantı: 0 kırık bağlantı, 0 orphan; 21/21 YAML ve Cross-Links geçerli. Yerel kaynak yolları, Markdown tablo hücreleri, kod/display-math blokları ve Türkçe karakter bütünlüğü kontrol edildi.
- Önerilen makale sayfa bütçesi 9,5 içerik + 0,5 rezerv = 10 olarak hesaplandı. Bağımsız inceleme bulguları giderildi; gerçek teslimlerin durumları tamamlanmış olarak gösterilmedi.
- docs/ altındaki 11 ham dosyanın SHA-256 değerleri çalışma başlangıcıyla birebir aynı. Önceki log.md içeriği byte düzeyinde korunarak yalnız yeni kayıtlar eklendi.

## [2026-12-12] query | Derinleştirilmiş literatür, formülasyon, çözücü, metaheuristic, benchmark ve ek fikirler sentezi
- Yedi yeni teknik derinleştirme sayfası eklendi (kanonik Türkçe proje sayfalarının yerini almadan onları tamamlar):
  - `wiki/project/formulation-deep-dive.md` (clique/Hall kesmeleri, logic-based Benders, gün-duyarlı/pencereli cezalar, LP sınırının ≈0 çıkma analizi, NP-zorluk indirgemesi)
  - `wiki/project/solvers-and-tooling.md` (HiGHS, PuLP/CBC, OR-Tools CP-SAT, SCIP, Gurobi karşılaştırması, tek tip gap formülü, CP-SAT/PuLP kod iskeletleri, Python 3.13 ortam kontrolü)
  - `wiki/project/heuristics-and-metaheuristics.md` (DSATUR/sıralama kuralları, Kempe zinciri ispatı, delta değerlendirme, Battistutta 2017 SA parametreleri, LAHC/GD, GA/ABC/PSO literatür sıralaması, MILP-LNS)
  - `wiki/project/benchmarks-and-datasets.md` (Toronto 13 örneği, ITC-2007 Track 1 kısıt/boyutları, Yeditepe Türkiye veri seti, Akdeniz-CSE sentetik üreteç şablonu)
  - `wiki/project/experiment-methodology.md` (Wilcoxon/Friedman+Holm/A12, performans profilleri, TTT grafikleri, repo iskeleti, TDD test listesi)
  - `wiki/project/research-ideas.md` (E1–E9 ek fikirler: LP-sınır açıklaması, yeniden çözüm duyarlılığı, HiGHS↔CP-SAT, SA sıcak başlatma, ε-kısıt Pareto, Streamlit canlı demo)
  - `wiki/project/references.md` (doğrulama işaretli ✅/🔶 genişletilmiş kaynakça)
- `wiki/labs-and-exam/labs-summary.md` içindeki Lab 01 `scipy.optimize.minimize` açıklaması gerçek notebook içeriğiyle hizalandı.
- `index.md` 28 wiki sayfası olarak güncellendi ve `exam-timetabling-project.md` çapraz bağlantıları eklendi.

## [2026-12-12] lint | 28 wiki sayfası, 327 yerel bağlantı doğrulandı
- Kontrol edilen toplam dosya: 31 (28 wiki sayfası + `index.md`, `AGENTS.md`, `log.md`).
- 327 yerel bağlantı: **0 kırık bağlantı**, **0 yetim sayfa**, 28/28 YAML üstbilgisi ve `## Cross-Links` bölümü eksiksiz.
- `docs/` altındaki 11 ham kaynak dosyası dokunulmadan korundu.

## [2026-12-12] ingest | docs/CSE-TR (1).xlsx
- `docs/CSE-TR (1).xlsx` (Akdeniz Üniversitesi Bilgisayar Mühendisliği 2026–2027 Güz Lisans Final Sınav Programı taslağı, 21–31 Aralık 2026) salt okunur olarak okundu.
- Yeni sayfa oluşturuldu: `wiki/project/akdeniz-exam-catalog.md` (**30 ders**, **12 sınav yeri**: D206, D205, Ylab1, Ylab2, Amfi4, Cad, Amfi3, BB04, BZ01, C208, Enformatik Lab 3, Enformatik Lab 1; 9 iş günü, 5 başlangıç saati, 0 oda çakışması).
- Kritik bulgular kaydedildi: 30 sınavın 23'ü (%76,7) 2–5 odaya bölünmüş (çoklu-oda bölünmesi gerçek gereklilik); aynı sınıf düzeyinde 5 aynı-gün çifti mevcut (4. sınıfta `CSE 427` 09:00 + `CSE 409` 10:30 ardışık); öğrenci sayısı ($n_e$), oda kapasiteleri ($C_r$) ve kayıt matrisi ($K$) eksik parametreler olarak işaretlendi.
- `index.md` (29 sayfa, 12 ham kaynak), `wiki/project/exam-timetabling-project.md` ve `wiki/project/data-and-benchmarks.md` güncellendi.

## [2026-12-12] lint | 29 wiki sayfası doğrulandı; docs/ uyarısı kaydedildi
- 29 wiki sayfası, 0 yetim sayfa; 324 wiki-içi bağlantı: **0 kırık bağlantı**.
- Uyarı: `docs/` klasöründe şu an yalnız `CSE-TR (1).xlsx` bulunmaktadır; daha önce ingest edilen 11 ders PDF/ipynb/docx dosyası `docs/` içinde bulunmadığından bu dosyalara giden 11 ham-kaynak bağlantısı çözülemiyor (bilgi sayfaları wiki'de korunmuştur).

## [2026-12-12] query | Akdeniz CSE oda kapasiteleri ve dönem öğrenci sayıları kaydedildi
- `wiki/project/akdeniz-exam-catalog.md` güncellendi: D-blok derslikleri (`D205`, `D206`) = 45, Amfiler (`Amfi3`, `Amfi4`) = 40, Lablar (`Ylab1`, `Ylab2`, `Cad`, `Enformatik Lab 1`, `Enformatik Lab 3`) = 45; her sınıf düzeyi (1–4) = 100 öğrenci (toplam 400).
- `BB04`, `BZ01`, `C208` dersliklerinin kapasiteleri teyit bekleyen alan olarak işaretlendi.

## [2026-12-12] query | BB04, BZ01 ve C208 kapasiteleri 45 olarak teyit edildi
- `wiki/project/akdeniz-exam-catalog.md` güncellendi: tüm 12 oda teyitli (10 × 45 + 2 × 40 = 530 koltuk/periyot).

## [2026-12-12] query | C_r tanımı "etkin sınav oturma kapasitesi" olarak netleştirildi
- `wiki/project/akdeniz-exam-catalog.md` güncellendi: 45 ve 40 değerlerinin normal ders kapasitesi değil, sınav oturma düzeninde aynı anda sınava girebilecek maksimum öğrenci sayısı ($C_r^{\text{exam}}$) olduğu açıkça kaydedildi.

## [2026-12-12] query | Çakışma çizgesi kuralları (aynı sınıf + 12 seçmeli kliği) wikiye işlendi
- `wiki/project/akdeniz-exam-catalog.md` güncellendi: 18 zorunlu ve 12 seçmeli ders işaretlendi.
- Müfredat-tabanlı çakışma çizgesi $G=(E,A)$ kesinleşti: 30 düğüm, **139 kenar** (yoğunluk 0,320), **5 maksimal klik** ($K_7, K_5, K_7, K_{11}, K_{12}$), $\omega(G)=12$.
- Mevcut taslak Excel'de seçmeli kuralını ihlal eden **1 gerçek çakışma** tespit edildi: `CSE 341` ve `CSE 409` (`2026-12-28 10:30`).

## [2026-12-12] query | Ders başına öğrenci sayısı varsayımı (n_e = 100) kaydedildi
- `wiki/project/akdeniz-exam-catalog.md` güncellendi: tüm dersler için başlangıç varsayımı $n_e = 100$ olarak sabitlendi (her sınav en az 3 oda, periyot başına en fazla 4 eşzamanlı sınav).

## [2026-12-12] query | Sınav süresi (d_e = 1 saat) ve 36 ayrık periyot yapısı kesinleştirildi
- `wiki/project/akdeniz-exam-catalog.md` güncellendi: $d_e = 60$ dk ile tüm başlangıç saatleri (`09:00`, `10:30`, `13:30`/`14:30`, `15:30`) çakışmasızdır (`14:30–15:30` ve `15:30–16:30` bitişik ama çakışmaz). 9 iş günü × 4 slot = **36 ayrık periyot** kesinleşti.

## [2026-12-12] query | Alttan alanlar (bitişik sınıf bağlaşımı) duyarlılık analizi gereksinimi eklendi
- `wiki/project/akdeniz-exam-catalog.md` güncellendi: bitişik sınıflar ($y \leftrightarrow y-1$) arasında alttan alan ortak öğrencilerin seed'li üreteçle türetilmesi ve $\rho \in \{0\%, 5\%, 10\%, 20\%\}$ taramasıyla duyarlılık analizi yapılması temel deney ekseni olarak kaydedildi.

## [2026-12-12] query | exam-opt uygulaması, deney çıktıları ve IEEE makale taslağı kaydı
- Kardeş kod reposu `c:\Users\Furkan\Desktop\exam-opt` oluşturuldu (`git init`, 3 yerel commit; remote/push yok).
- Modüller ve deneyler tamamlandı: DSATUR greedy, Kempe/oda-onarım tabanlı Simulated Annealing (SA) ve HiGHS tabanlı sıcak başlatmalı MILP (lazy no-good kesmeleriyle) Akdeniz CSE verisi ($\rho \in \{0, 5, 10, 20\}\%$) üzerinde koşuldu ve bağımsız validator ile doğrulandı.
- Temel deney bulgusu: SA her $\rho$ değerinde en iyi sonucu verdi; MILP yalnız $\rho=0$ durumunda sıcak başlangıcı iyileştirebildi, $\rho>0$ örneklerinde 60 sn içinde başlangıçta kaldı ve yakınlık doğrusallaştırmasının zayıf LP gevşetmesi nedeniyle alt sınır 0'da kaldı.
- IEEE makale taslağı oluşturuldu: `paper/paper.tex` (+ `sec_intro_model.tex`, `sec_method.tex`, `sec_results.tex`, `refs.tex`, `paper/figures/`, `paper/paper.pdf`, şu an 3 sayfa).
- `index.md` güncellenerek `paper/paper.tex` eklendi.

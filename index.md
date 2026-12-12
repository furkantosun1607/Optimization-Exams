# Optimization Theory & Applications — Wiki

> **CSE 413 / 5013** · Akdeniz Üniversitesi · Güz 2026–2027 · Dr. Taha Yiğit Alkan  
> **Son içerik güncellemesi:** 2026-12-12 · **29 wiki sayfası** · **12 ingest edilmiş kaynak** (`docs/` içinde güncel: `CSE-TR (1).xlsx`)  
> [İşlem günlüğü](log.md) · [Çalışma kuralları](AGENTS.md) · [İçerik denetimi](wiki/project/wiki-audit.md)

Her sorguda önce bu kataloğu okuyun, sonra ilgili 2–3 sayfaya geçin. Proje belgeleri Türkçe; mevcut ders özetleri İngilizce korunmuştur. Formüller ve kaynak adları ders notlarıyla uyumludur.

## Projeye hızlı başlangıç

**[Sınav yer–tarih–saat optimizasyonu rehberi](wiki/project/exam-timetabling-project.md)** → [gerçek veriyi hazırlama](wiki/project/data-and-benchmarks.md) → [model](wiki/project/mathematical-model.md) → [algoritmalar](wiki/project/algorithms-and-validation.md) → [deneyler](wiki/project/experimental-protocol.md).

**Teslim yolu:** [Paylaşılan yönerge ve gereksinim matrisi](wiki/project/project-requirements.md) → [IEEE makale + tüm sonuçları üreten kod + grafik özet planı](wiki/project/paper-and-delivery-plan.md). IEEE biçimi, en fazla 10 sayfa, kod ve grafik özet kullanıcı tarafından paylaşılan metinle doğrulandı. GitHub isteğe bağlı; bölüm iskeleti öneridir.

Gerçek verinin mevcut olduğu kullanıcı tarafından bildirildi; bu oturumda dosyaları incelenmedi. Solver veya deney sonucu henüz yok. Proje varsayımları, ölçülmüş bulgular ve gelecek fikirler ayrı işaretlidir.

| Sorunuz | Önce okuyun |
|---|---|
| Teslim şartlarını nasıl eksiksiz karşılarız? | [Gereksinimler](wiki/project/project-requirements.md), [makale ve teslim planı](wiki/project/paper-and-delivery-plan.md) |
| Hangi modeli ve oda politikasını kullanacağız? | [Model](wiki/project/mathematical-model.md), [açık kararlar](wiki/project/research-ideas-and-decisions.md) |
| Carter ve ITC sonuçları karşılaştırılabilir mi? | [Veri profilleri](wiki/project/data-and-benchmarks.md), [literatür](wiki/project/similar-problems-and-literature.md) |
| Solver optimal mi, sadece fizibil mi? | [Alt sınırlar](wiki/concepts/integer-programming-and-bounds.md), [deney protokolü](wiki/project/experimental-protocol.md) |
| Projeyi nasıl daha değerli yapabiliriz? | [Onarım, adalet ve dayanıklılık fikirleri](wiki/project/research-ideas-and-decisions.md) |
| Wikide hangi hatalar giderildi? | [Denetim ve kanıt sınırları](wiki/project/wiki-audit.md) |

## Ders ve sınav

| Sayfa | Özet | Kaynak / durum |
|---|---|---|
| [Course Overview & Roadmap](wiki/course-overview.md) | 15 hafta, öğrenme çıktıları, 30/30/40 değerlendirme; üç proje teslimi, sunum ve AI politikası. | Müfredat PDF s. 1–2 + kullanıcı tarafından paylaşılan proje yönergesi |
| [Labs Summary & Code Patterns](wiki/labs-and-exam/labs-summary.md) | NumPy/SciPy/PuLP örnekleri, gradient-check sınırları ve araç API ayrımı. | Lab 01–02, Week 03–04; tanısal örnek iyileştirildi |
| [Midterm Preparation Notes](wiki/labs-and-exam/midterm-prep.md) | Simplex, modelleme ve sınıflandırma için hazırlık; beklentiler kesin sınav sorusu garantisi değildir. | `midterm.docx`, `theory.docx`, Week 01–06 |

## Kuram ve projeye bağlantısı

| Sayfa | Özet | Kaynak / durum |
|---|---|---|
| [Problem Formulation & Taxonomy](wiki/concepts/problem-formulation-and-taxonomy.md) | Standart form, değişken–amaç–kısıt, dört sınıflandırma ekseni ve altı adımda modelleme. | Week 01 |
| [Calculus, Curvature & Convexity](wiki/concepts/calculus-curvature-and-convexity.md) | Normlar, türevler, Hessian, Taylor ve konvekslik; tekillik/varlık koşulları açıklandı. | Week 02; matematiksel koşullar düzeltildi |
| [Numerical Reality](wiki/concepts/numerical-reality.md) | Floating point, finite differences, complex-step sınırları ve genel/SPD koşul sayısı ayrımı. | Week 02, Lab 02 |
| [Linear Programming & Simplex](wiki/concepts/linear-programming-and-simplex.md) | LP geometrisi, tableau, reduced cost, dejenerasyon ve başlangıç bazının koşulları. | Week 03 |
| [Duality & Sensitivity](wiki/concepts/duality-and-sensitivity.md) | Dual LP, gölge fiyatı, complementary slackness; tamsayılı duyarlılık ve araç rolleri. | Week 04 |
| [Unconstrained Optimization](wiki/concepts/unconstrained-optimization.md) | GD, backtracking, Newton ve BFGS/L-BFGS; yerel adım ve secant koşulu. | Week 05–06 |
| [Tamsayılı Programlama ve Alt Sınırlar](wiki/concepts/integer-programming-and-bounds.md) | LP gevşetme, incumbent/bound, branch-and-bound, clique ve simetri. | **Yeni ek proje sentezi**; Week 12 slaytı ingest edilmedi |

## Proje bilgi tabanı

| Sayfa | Özet | Kaynak / durum |
|---|---|---|
| [Proje Rehberi](wiki/project/exam-timetabling-project.md) | Kapsam, okuma yolu, dört yetkinlik, üç teslim ve rapor iskeleti. | Yerel dersler + paylaşılan yönerge; güncellendi |
| [Proje Gereksinimleri](wiki/project/project-requirements.md) | Yönergenin aslı, zorunlu/öneri/isteğe bağlı ayrımı ve dört yetkinlik için kanıt matrisi. | Yeni; kullanıcı mesajı kaynak olarak korundu |
| [Makale ve Teslim Planı](wiki/project/paper-and-delivery-plan.md) | 10 sayfa bütçesi, tüm sonuçların kodla üretimi, iddia/çıktı kaydı, veri erişimi ve grafik özet brifi. | Yeni teslim tasarımı; makale/kod/görsel henüz üretilmedi |
| [Matematiksel Model](wiki/project/mathematical-model.md) | Hard constraints, çift yönlü yakınlık doğrusal gösterimi, bölünmüş sınav kapasitesi ve boş koltuk hesabı. | Yeni, kendi türetimimiz; kurum varsayımları açık |
| [Gerçek Veri ve Benchmark Sözleşmesi](wiki/project/data-and-benchmarks.md) | Takma kimlikli kayıtlar, sınav kapasitesi, takvim, ön kontroller, veri manifesti ve değerlendirici erişimi. | Gerçek dosyalar henüz eşlenmedi; tüm sonuçların üretim şartıyla bağlandı |
| [Akdeniz CSE Sınav Kataloğu](wiki/project/akdeniz-exam-catalog.md) | `docs/CSE-TR (1).xlsx` dosyasından çıkarılan 30 ders, 12 sınav yeri (D206, D205, Ylab1/2, Amfi3/4 vb.), 9 günlük taslak takvim ve çoklu-oda bölünme bulguları. | `docs/CSE-TR (1).xlsx` ingest edildi (2026-12-12) |
| [Algoritmalar ve Doğrulama](wiki/project/algorithms-and-validation.md) | DSATUR, MILP, SA, oda onarımı, bağımsız validator ve gelecekteki TDD sırası. | Yeni tasarım; uygulanmış kod değil |
| [Deney Protokolü](wiki/project/experimental-protocol.md) | Eşit bütçe, seed, fizibilite, alt sınır, duyarlılık ve makaledeki her sonucun üretim bağlantısı. | Tasarım; deney yok |
| [Literatür ve Benzer Problemler](wiki/project/similar-problems-and-literature.md) | 7 izlenebilir kaynak kaydı; Carter/ITC, yöntemler, 2024 taraması ve 2025 dayanıklılık çalışması. | Web kaynakları/künye kontrolü: 2026-12-10; erişim sınırları kayıtlı |
| [Araştırma Fikirleri ve Kararlar](wiki/project/research-ideas-and-decisions.md) | Onarım, adalet, yerel MILP, belirsizlik ve kabul edilen stres altında oda–periyot tasarrufu. | Hipotezler; 10 sayfaya uygun tek genişletme seçimi önerilir |
| [Wiki Denetimi](wiki/project/wiki-audit.md) | İlk denetim ve yeni yönerge sonrası durum, düzeltmeler ve kontrol sonuçları. | Tarihsel bulgular ile güncel gereksinim bilgisi ayrıldı |
| [Wiki Geliştirme Planı](wiki/project/wiki-improvement-plan.md) | İlk kapsam ve paylaşılan yönergeye uyum görevleri/kabul kontrolleri. | Çalışma kaydı |
| [exam-opt Uygulama Planı](wiki/project/plans/2026-12-12-exam-opt-implementation-plan.md) | `exam-opt/` reposu için 8 görevlik TDD uygulama planı. | `writing-plans` (2026-12-12) |
| [IEEE Makale Taslağı (`paper/paper.tex`)](paper/paper.tex) | 3 sayfalık IEEEtran taslağı + `paper/paper.pdf` + `paper/figures/` deney tabloları/grafikleri. | Uygulama & deney sonrası oluşturuldu (2026-12-12) |

### Teknik derinleştirme ve literatür referansları (İngilizce / ek)

| Sayfa | Özet | Rol |
|---|---|---|
| [MILP Formulation Deep-Dive](wiki/project/formulation-deep-dive.md) | Clique ve Hall kesmeleri, logic-based Benders, gün-duyarlı/pencereli cezalar, LP sınırının ≈0 çıkma analizi ve NP-zorluk ispatı. | [Matematiksel Model](wiki/project/mathematical-model.md) için teknik derinleştirme |
| [Solvers & Python Tooling](wiki/project/solvers-and-tooling.md) | HiGHS, PuLP/CBC, OR-Tools CP-SAT, SCIP, Gurobi karşılaştırması, tek tip gap formülü, CP-SAT/PuLP kod iskeletleri ve yeniden çözüm duyarlılığı. | [Algoritmalar](wiki/project/algorithms-and-validation.md) için araç referansı |
| [Heuristics, Metaheuristics & Matheuristics](wiki/project/heuristics-and-metaheuristics.md) | DSATUR/sıralama kuralları, Kempe zinciri ispatı, delta değerlendirme, ITC-2007 SA parametreleri, LAHC, GA/ABC/PSO sıralaması ve MILP-LNS. | [Algoritmalar](wiki/project/algorithms-and-validation.md) için metaheuristic referansı |
| [Benchmarks & Datasets](wiki/project/benchmarks-and-datasets.md) | Toronto (Carter) 13 örneği, ITC-2007 Track 1 kısıt/boyutları, Yeditepe (Türkiye) veri seti ve Akdeniz-CSE sentetik üreteç şablonu. | [Veri Sözleşmesi](wiki/project/data-and-benchmarks.md) için dış benchmark referansı |
| [Experiment Methodology & Reproducibility](wiki/project/experiment-methodology.md) | Wilcoxon/Friedman+Holm/$A_{12}$ testleri, performans profilleri, TTT grafikleri, repo yapısı ve TDD test listesi. | [Deney Protokolü](wiki/project/experimental-protocol.md) için istatistik/kod referansı |
| [Ek Araştırma Fikirleri](wiki/project/research-ideas.md) | LP-sınır açıklaması, yeniden çözüm duyarlılığı, HiGHS↔CP-SAT karşılaştırması, SA sıcak başlatma, Pareto ve Streamlit canlı demo adayları. | [Araştırma Fikirleri ve Kararlar](wiki/project/research-ideas-and-decisions.md) tamamlayıcısı |
| [Project Bibliography](wiki/project/references.md) | Doğrulama durumlu (✅ / 🔶) genişletilmiş kaynakça: taramalar, exact/MILP, metaheuristics, adalet, istatistik ve karmaşıklık. | [Literatür](wiki/project/similar-problems-and-literature.md) için genişletilmiş kaynakça |

## Henüz bulunmayan ders kaynakları

Week 07–14 slaytları depoda yoktur. Aşağıdaki başlıklar müfredattan gelir; içerikleri ingest edilmiş sayılmaz:

| Hafta | Konu |
|---|---|
| 07 | Lagrange çarpanları ve KKT |
| 08–09 | Konveks optimizasyon, LP–QP–SOCP–SDP, CVXPY/DCP |
| 10–11 | SGD/Momentum/Adam ve otomatik türev/backprop |
| 12 | Tamsayılı programlama, LP gevşetme, branch-and-bound ve kesmeler |
| 13 | Dinamik programlama ve ağ optimizasyonu |
| 14 | SA, GA, PSO ve ABC |
| 15 | Proje sunumları: 15 dakika + canlı demo |

Yeni ders materyali geldiğinde [AGENTS.md](AGENTS.md) ingest akışı izlenir. AI yardımı rapor/koda taşınırsa müfredat gereği nasıl kullanıldığı açıklanmalıdır.

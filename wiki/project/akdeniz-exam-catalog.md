---
title: Akdeniz CSE Sınav Kataloğu — Dersler, Sınav Yerleri ve Taslak Takvim
category: project
sources:
  - docs/CSE-TR (1).xlsx
updated: 2026-12-12
tags: [akdeniz-cse, exam-rooms, courses, real-data, ingest, timetable]
---

# Akdeniz CSE Sınav Kataloğu (2026–2027 Güz Final Taslağı)

> **Ham kaynak:** `docs/CSE-TR (1).xlsx` (sayfa: `Sınav Programı`, salt okunur).  
> **Kapsam:** Akdeniz Üniversitesi Bilgisayar Mühendisliği · 2026–2027 Güz Yarıyılı · Lisans Final Sınav Programı (taslak, 21–31 Aralık 2026).  
> **Özet:** **30 ders/sınav** (1. sınıf: 7, 2. sınıf: 5, 3. sınıf: 7, 4. sınıf: 11) · **400 öğrenci** (her sınıf düzeyi/dönem 100 kişi) · **12 sınav yeri (sınıf/amfi/lab)** · **9 iş günü** · **5 başlangıç saati** · **0 oda çakışması**.

---

## 1. Sınav Yerleri (12 Sınıf / Amfi / Laboratuvar)

Sınavların yapıldığı tüm sınıflar Excel'deki kullanım sıklığına göre sıralanmıştır.

> **Önemli Kapasite Tanımı ($C_r$ = Etkin Sınav Kapasitesi):** Aşağıdaki sayılar sınıfların normal ders (fiziksel) kapasitesi **değil**, sınav oturma düzeninde (aralıklı oturma / kopya önleme kuralı gereği) **aynı anda sınava girebilecek maksimum öğrenci sayısıdır** (örneğin bir amfinin fiziksel ders kapasitesi ~100 kişi olsa bile sınav anında en fazla 40 öğrenci oturtulabilmektedir). Modeldeki $C_r$ parametresi doğrudan bu **etkin sınav kapasitesini** temsil eder: **tüm derslik ve lablar = 45**, **Amfiler = 40**.

| # | Sınav Yeri | Tür | Kullanım Sayısı | Kullanıldığı Dersler | Etkin Sınav Kapasitesi $C_r$ |
|---|---|---|---|---|---|
| 1 | **D206** | Derslik (D blok) | 19 | FİZ 175, CSE 105, CSE 221, CSE 213, CSE 203, CSE 211, CSE 351, CSE 377, CSE 301, CSE 303, CSE 321, CSE 435, CSE 481, CSE 413, CSE 427, CSE 409, CSE 425, CSE 439, CSE 433 | **45** |
| 2 | **D205** | Derslik (D blok) | 12 | MAT 151, FİZ 175, FİZ 173, CSE 181, CSE 221, CSE 213, CSE 203, CSE 351, CSE 301, CSE 321, CSE 439, CSE 433 | **45** |
| 3 | **Ylab1** | Bilgisayar Lab | 10 | CSE 181, CSE 105, CSE 101T, CSE 101L, CSE 201, CSE 381, CSE 341, CSE 483, CSE 445, CSE 415 | **45** |
| 4 | **Ylab2** | Bilgisayar Lab | 9 | CSE 181, CSE 105, CSE 101T, CSE 101L, CSE 201, CSE 203, CSE 341, CSE 483, CSE 415 | **45** |
| 5 | **Amfi4** | Amfi | 5 | MAT 151, FİZ 175, CSE 211, CSE 303, CSE 435 | **40** |
| 6 | **Cad** | Bilgisayar/CAD Lab | 4 | CSE 181, CSE 105, CSE 101T, CSE 101L | **45** |
| 7 | **Amfi3** | Amfi | 3 | FİZ 173, CSE 221, CSE 481 | **40** |
| 8 | **BB04** | Derslik (B blok) | 3 | MAT 151, FİZ 173, CSE 301 | **45** |
| 9 | **BZ01** | Derslik (B zemin) | 2 | CSE 439, CSE 433 | **45** |
| 10 | **C208** | Derslik (C blok) | 2 | CSE 213, CSE 321 | **45** |
| 11 | **Enformatik Lab 3** | Enformatik Lab | 2 | CSE 181, CSE 105 | **45** |
| 12 | **Enformatik Lab 1** | Enformatik Lab | 1 | CSE 101T | **45** |

**Kapasite özeti:** 12 odanın tamamı teyit edildi — periyot başına toplam **etkin sınav kapasitesi** $10\times 45 + 2\times 40 =$ **530 öğrenci / periyot** (normal ders kapasitesi değil, sınav oturma düzeni sınırı).

---

## 2. Ders Listesi ve Taslak Sınav Programı (30 Ders)

### 1. Sınıf (7 Ders)
| Ders Kodu | Ders Adı | Tarih | Gün | Saat | Sınav Yeri (Oda Sayısı) |
|---|---|---|---|---|---|
| **MAT 151** | Mathematics I | 2026-12-22 | Salı | 13:30 | Amfi4, BB04, D205 (3) |
| **FİZ 175** | Physics I Laboratory | 2026-12-23 | Çarşamba | 09:00 | Amfi4, D205, D206 (3) |
| **FİZ 173** | Physics I | 2026-12-23 | Çarşamba | 13:30 | Amfi3, BB04, D205 (3) |
| **CSE 181** | Natural Sciences | 2026-12-28 | Pazartesi | 13:30 | D205, Ylab1, Ylab2, Cad, Enformatik Lab 3 (5) |
| **CSE 105** | Introduction to Computer Science | 2026-12-29 | Salı | 10:30 | D206, Ylab1, Ylab2, Cad, Enformatik Lab 3 (5) |
| **CSE 101T** | Computer Programming I | 2026-12-30 | Çarşamba | 13:30 | Ylab1, Ylab2, Cad, Enformatik Lab 1 (4) |
| **CSE 101L** | Computer Programming I Laboratory | 2026-12-31 | Perşembe | 15:30 | Ylab1, Ylab2, Cad (3) |

### 2. Sınıf (5 Ders)
| Ders Kodu | Ders Adı | Tarih | Gün | Saat | Sınav Yeri (Oda Sayısı) |
|---|---|---|---|---|---|
| **CSE 221** | Discrete Mathematics I | 2026-12-21 | Pazartesi | 13:30 | Amfi3, D205, D206 (3) |
| **CSE 201** | Data Structures | 2026-12-23 | Çarşamba | 15:30 | Ylab1, Ylab2 (2) |
| **CSE 213** | Microcontroller Programming | 2026-12-24 | Perşembe | 09:00 | C208, D205, D206 (3) |
| **CSE 203** | Object-Oriented Analysis and Design | 2026-12-29 | Salı | 13:30 | D205, D206, Ylab2 (3) |
| **CSE 211** | Digital Design | 2026-12-30 | Çarşamba | 09:00 | Amfi4, D206 (2) |

### 3. Sınıf (7 Ders: 3 Zorunlu, 4 Seçmeli)
| Ders Kodu | Ders Adı | Tür | Tarih | Gün | Saat | Sınav Yeri (Oda Sayısı) |
|---|---|---|---|---|---|---|
| **CSE 351** | Design Patterns | Seçmeli | 2026-12-21 | Pazartesi | 10:30 | D205, D206 (2) |
| **CSE 381** | Principles of User Interface Design | Seçmeli | 2026-12-22 | Salı | 09:00 | Ylab1 (1) |
| **CSE 377** | Game Programming | Seçmeli | 2026-12-22 | Salı | 13:30 | D206 (1) |
| **CSE 301** | Algorithms | Zorunlu | 2026-12-23 | Çarşamba | 10:30 | BB04, D205, D206 (3) |
| **CSE 303** | Fundamentals of Operating Systems | Zorunlu | 2026-12-24 | Perşembe | 15:30 | Amfi4, D206 (2) |
| **CSE 321** | Statistical Inference and Computation | Zorunlu | 2026-12-25 | Cuma | 09:00 | C208, D205, D206 (3) |
| **CSE 341** | Fundamentals of System Administration | Seçmeli | 2026-12-28 | Pazartesi | 10:30 | Ylab1, Ylab2 (2) |

### 4. Sınıf (11 Ders: 3 Zorunlu, 8 Seçmeli)
| Ders Kodu | Ders Adı | Tür | Tarih | Gün | Saat | Sınav Yeri (Oda Sayısı) |
|---|---|---|---|---|---|---|
| **CSE 435** | Formal Languages and Automata | Zorunlu | 2026-12-21 | Pazartesi | 15:30 | Amfi4, D206 (2) |
| **CSE 481** | Engineering Economics | Zorunlu | 2026-12-22 | Salı | 09:00 | Amfi3, D206 (2) |
| **CSE 413** | Optimization Theory and Applications | Seçmeli | 2026-12-24 | Perşembe | 10:30 | D206 (1) |
| **CSE 483** | Entrepreneurship | Zorunlu | 2026-12-25 | Cuma | 14:30 | Ylab1, Ylab2 (2) |
| **CSE 427** | Wireless Sensor Networks | Seçmeli | 2026-12-28 | Pazartesi | 09:00 | D206 (1) |
| **CSE 409** | Introduction to Natural Language Processing | Seçmeli | 2026-12-28 | Pazartesi | 10:30 | D206 (1) |
| **CSE 425** | Network Security | Seçmeli | 2026-12-29 | Salı | 09:00 | D206 (1) |
| **CSE 445** | Deep Learning | Seçmeli | 2026-12-29 | Salı | 13:30 | Ylab1 (1) |
| **CSE 415** | Fundamentals of Cloud Computing | Seçmeli | 2026-12-30 | Çarşamba | 15:30 | Ylab1, Ylab2 (2) |
| **CSE 439** | Distributed and Parallel Computing | Seçmeli | 2026-12-31 | Perşembe | 09:00 | BZ01, D205, D206 (3) |
| **CSE 433** | Advanced Mobile Programming | Seçmeli | 2026-12-31 | Perşembe | 13:30 | BZ01, D205, D206 (3) |

---

## 2.5. Çakışma Çizgesi $G = (E, A)$ — Yapısal Kural Bazlı Tanım

Kullanıcı tarafından tanımlanan kesin kurum kuralları (bireysel öğrenci kayıt matrisi yerine müfredat-tabanlı çakışma kuralları):
1. **Aynı sınıf kuralı:** Aynı sınıf düzeyindeki (1., 2., 3. veya 4. sınıf) dersler aynı periyotta yapılamaz.
2. **Seçmeli havuzu kuralı:** 12 seçmeli dersin hiçbiri başka bir seçmeli dersle aynı periyotta yapılamaz (`CSE 351`, `CSE 381`, `CSE 377`, `CSE 341`, `CSE 413`, `CSE 427`, `CSE 409`, `CSE 425`, `CSE 445`, `CSE 415`, `CSE 439`, `CSE 433`).

**Çizgenin kesin yapısal özellikleri (doğrudan MILP klik kesmelerine dönüşür!):**
- **Toplam düğüm:** $\lvert E\rvert = 30$ (18 zorunlu, 12 seçmeli).
- **Toplam çakışma kenarı:** $\lvert A\rvert = \mathbf{139} / 435$ (**yoğunluk = 0,320** — Toronto `ear-f-83` / `yor-f-83` yoğunluğuna çok yakın).
- **5 Maksimal Klik ($\mathcal{C}$):**
  1. $C_1$ (1. sınıf): 7 ders ($K_7$)
  2. $C_2$ (2. sınıf): 5 ders ($K_5$)
  3. $C_3$ (3. sınıf): 7 ders ($K_7$)
  4. $C_4$ (4. sınıf): 11 ders ($K_{11}$)
  5. $C_{\text{elec}}$ (tüm seçmeliler): **12 ders ($K_{12}$)** $\Longrightarrow$ **klik sayısı $\omega(G) = 12$** (en az 12 farklı periyot zorunlu!).
- **MILP avantajı:** 139 ikili çakışma kısıtı ($x_{i,t}+x_{j,t}\le 1$) yerine bu **yalnızca 5 klik kısıtıyla** ($\sum_{e\in C} x_{e,t}\le 1$) tüm çakışmalar eksiksiz ve LP-gevşetme açısından çok daha sıkı biçimde ifade edilir!
- **Taslak Excel'de yakalanan gerçek çakışma:** Mevcut taslakta **`CSE 341`** (seçmeli) ile **`CSE 409`** (seçmeli) aynı gün ve saatte (**`2026-12-28 10:30`**) planlanmış — seçmeli havuzu kuralına göre **1 sert çakışma** mevcut. Optimizasyon modelimiz bu çakışmayı sıfırlayıp aynı gün/ardışık sınav yükünü de azaltacaktır.
- **Alttan alanlar (Retake / Bitişik Sınıf Bağlaşımı — Temel Duyarlılık Ekseni):**
  - Temel çizgede ($\rho = 0$) 1. ve 2. sınıf klikleri diğer sınıflardan tamamen ayrışıktır; gerçekte ise üst sınıf öğrencileri bir alt sınıfın zorunlu derslerini (örn. 2→1 `MAT 151`, `FİZ 173`, `CSE 101T`; 3→2 `CSE 201`, `CSE 221`; 4→3 `CSE 301`, `CSE 303`) alttan alabilmektedir.
  - **Modelleme ve deney kararı (kullanıcı girdisi):** Bitişik sınıflar ($y \leftrightarrow y-1$) arasındaki küçük ortak öğrenci sayıları deterministik **seed'li üreteçle** (`numpy.random.default_rng(seed)`) türetilecek ve alttan alma oranı **$\rho \in \{0\%, 5\%, 10\%, 20\%\}$** taranarak **duyarlılık analizi** yapılacaktır.
  - Bu tarama hem çakışma yoğunluğunun ve klik yapısının büyümesini hem de MILP / CP-SAT / SA yöntemlerinin artan sınıflar-arası bağlaşım altındaki dayanıklılığını (fizibilite, ceza artışı, çözüm süresi ve MIP gap) doğrudan ölçer.

---

## 3. Takvim Yapısı ve Modelleme İçin Kritik Bulgular

1. **Takvim ızgarası ve sınav süresi ($d_e = 1$ saat):**
   - **Süre kuralı (kullanıcı girdisi):** Tüm sınavlar **$d_e = 60$ dakika (1 saat)** sürer.
   - **9 iş günü** (`2026-12-21`–`2026-12-25` ve `2026-12-28`–`2026-12-31`, hafta sonu yok) × **4 ayrık periyot/gün** = **36 çakışmasız periyot**:
     - *Pazartesi–Perşembe:* `09:00–10:00`, `10:30–11:30`, `13:30–14:30`, `15:30–16:30`
     - *Cuma:* `09:00–10:00`, `10:30–11:30`, `14:30–15:30`, `15:30–16:30` *(13:30 yerine 14:30 kaydırılmış; 1 saatlik sürede `14:30–15:30` ile `15:30–16:30` zaman olarak **çakışmaz**).*
2. **Çoklu derslik bölünmesi (Multi-room splitting) gerçek bir gereklilik:**
   - 1 oda: 7 sınav · 2 oda: 9 sınav · 3 oda: 11 sınav · 4 oda: 1 sınav · 5 oda: 2 sınav.
   - 30 sınavın **23'ü (%76,7) birden fazla sınıfa bölünmüş**; bu nedenle modelde tek-oda kısıtı yerine bölünmüş sınav kısıtı (`y[e,r,t]`) kullanılmalıdır.
3. **Laboratuvar gereksinimi ipucu:** Bazı dersler yalnızca bilgisayar laboratuvarlarında (`CSE 101T`, `CSE 101L`, `CSE 201`, `CSE 381`, `CSE 341`, `CSE 483`, `CSE 445`, `CSE 415`) yapılmaktadır; ders–oda uyumluluk matrisi (`allowed_rooms[e]`) eklenebilir.
4. **Mevcut taslakta aynı sınıf düzeyinde aynı gün çiftleri (5 çift):**
   - 1. sınıf (`2026-12-23`): `FİZ 175` (09:00) + `FİZ 173` (13:30)
   - 3. sınıf (`2026-12-22`): `CSE 381` (09:00) + `CSE 377` (13:30)
   - 4. sınıf (`2026-12-28`): `CSE 427` (09:00) + `CSE 409` (10:30) — **ardışık!**
   - 4. sınıf (`2026-12-29`): `CSE 425` (09:00) + `CSE 445` (13:30)
   - 4. sınıf (`2026-12-31`): `CSE 439` (09:00) + `CSE 433` (13:30)
   - Bu gerçek taslak, makalede **"Mevcut Kurumsal Taslak (Manual/Draft Baseline)"** olarak da kıyaslanabilir!
5. **Öğrenci sayısı ($n_e$) ve varsayım kaydı:**
   - **Karar (kullanıcı girdisi):** Şimdilik **tüm dersler için $n_e = 100$** öğrenci kabul edilmektedir *(gerçek ders bazlı sayılar gelirse tek parametre değişikliğiyle güncellenebilir)*.
   - **Doğrudan kapasite sonucu:** Herhangi 2 odanın toplamı en fazla $2\times 45 = 90 < 100$ olduğundan, $n_e=100$ varsayımı altında **her sınav en az 3 oda** gerektirir ($3\times 45 = 135$, $2\times 45+40=130$ veya $45+2\times 40=125 \ge 100$). 12 oda ile aynı periyotta en fazla **4 sınav** ($4\times 3 = 12$ oda) eşzamanlı yapılabilir.
   - **Durum:** Tüm temel problem parametreleri (30 ders, 12 oda, etkin sınav kapasiteleri, 5 kliklik çakışma çizgesi, $n_e=100$, $d_e=1$ saat, 36 ayrık periyot) eksiksiz tanımlandı — **kodlamaya ve deney tasarımına hazır**.

## Cross-Links
- [Gerçek Veri ve Benchmark Sözleşmesi](data-and-benchmarks.md)
- [Matematiksel Model](mathematical-model.md)
- [MILP Formulation Deep-Dive](formulation-deep-dive.md)
- [Proje Rehberi](exam-timetabling-project.md)
- [Ana Katalog](../../index.md)

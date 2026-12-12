---
title: Wiki geliştirme planı ve kapsamı
category: project
sources:
  - AGENTS.md
  - docs/27G_CSE413_5013_Optimization_Theory_Syllabus.pdf
updated: 2026-12-10
tags: [wiki-maintenance, plan, verification, research]
---

# Wiki geliştirme planı

> **Amaç:** Sınav yer–tarih–saat optimizasyonu projesini, kaynakları izlenebilen ve uygulanabilir bir araştırma wikisiyle desteklemek.
> **Yürütme:** Belge ve araştırma işi bu oturumda doğrudan yürütülür; sonunda bağımsız içerik incelemesi yapılır. Bu belge bir solver geliştirme veya deney sonuç raporu değildir.

## Tasarım ve yaklaşım

Mevcut kavram sayfaları korunacak; proje ana sayfası kısa bir yönlendirme merkezine dönüşecek. Ayrıntılı matematik, veri, algoritma, deney ve fikirler ayrı sayfalarda tutulacak. Böylece aynı kuralın birden fazla yerde çelişkili tanımlanması önlenecek.

Yalnızca bağlantı düzeltmesi, kaynak doğrulamalı proje genişletmesi ve tüm dersi yeniden yazma seçenekleri değerlendirildi. Kullanıcının proje odaklı iyileştirme isteği doğrultusunda ikinci yaklaşım uygulanır. Bu kapsam tercihi asistanın önerisidir; kurumsal proje kurallarını veya henüz seçilmemiş genişletmeleri onaylanmış saymaz.

## Değişmez sınırlar

- `docs/` altındaki dosyalara yazılmaz; ham dosyaların SHA-256 değerleri önce/sonra karşılaştırılır.
- Plan ve denetim de `wiki/` altında kataloglanır; `docs/` yalnızca ham kaynak alanıdır.
- Yeni her sayfa YAML üstbilgisi, tarih, kaynaklar ve `Cross-Links` taşır.
- Dış kaynak bilgisi, yerel ders kaynağı, kendi türetimimiz ve araştırma hipotezi ayırt edilir.
- Solver, veri üretici veya deney programı uygulanmaz; matematik örnekleri geçici doğrulamalarla sınanır.
- Çalışma klasörü Git deposu değildir; dal, worktree veya commit oluşturulmaz.

## İnceleme odağı

1. Carter ile ITC puanı ve oda politikası karışmamalı.
2. Sınav çiftinin her iki zaman sıralaması da cezaya girmeli.
3. Bölünmüş sınav kapasitesi, gerçek boş koltuk sayısı ve oda sayısı birbirine karışmamalı.
4. Zaman aşımı, çözüm bulunamaması ve kanıtlanmış uygunsuzluk ayrılmalı.
5. Ders gerekliliği ve literatürde yenilik iddiası kaynağı aşmamalı.

## Uygulama adımları

- [x] **1. Envanter ve kanıt:** 11 wiki sayfasını, 11 ham kaynağın envanterini, bağlantıları ve proje açısından temel kaynak iddialarını kontrol et. Bulguları [denetim sayfasına](wiki-audit.md) yaz.
- [x] **2. Matematik ve kuram:** [Ana modeli](mathematical-model.md) ve [tamsayılı programlama köprüsünü](../concepts/integer-programming-and-bounds.md) yaz; yön, kapasite ve alt sınır örneklerini elle/sonlu taramayla kontrol et.
- [x] **3. Uygulama zemini:** [Veri sözleşmesi](data-and-benchmarks.md), [algoritma ve doğrulama tasarımı](algorithms-and-validation.md), [deney protokolü](experimental-protocol.md) oluştur. Aynı modelin bütün yöntemlerce kullanıldığını açıkla.
- [x] **4. Araştırma ve gezinme:** [Literatürü](similar-problems-and-literature.md) doğrulanmış kaynaklarla yenile; [fikirleri](research-ideas-and-decisions.md) hipotez ve kabul ölçütleriyle yaz. Ana sayfayı ve `index.md` yönlendirmesini güncelle.
- [x] **5. Son inceleme:** Bağımsız içerik incelemesi, YAML/bağlantı/orphan kontrolü, küçük matematik örnekleri ve ham dosya hash karşılaştırması yap; `log.md` dosyasına append-only `query` ve `lint` kayıtlarını ekle.

## Kabul ölçütleri

Tüm wiki sayfaları katalogdan erişilebilir; yerel bağlantılar ve zorunlu metadata geçerlidir. Kritik model hataları karşı örnekleriyle açıklanır. Harici kaynaklarda erişim sınırlaması varsa belirtilir. Geliştirme fikirleri deneyle desteklenmiş sonuç gibi sunulmaz. Gelecek haftaların bulunmayan slaytları okunmuş gibi gösterilmez.

## Ek çalışma: paylaşılan teslim yönergesine uyum

**Tetikleyici:** Kullanıcı 2026-12-10 tarihinde yönergenin tam metnini paylaştı. IEEE biçimi, en fazla 10 sayfa, makaledeki her sonucu üreten kod ve grafik özet artık bu metinle doğrulanmış gereksinimlerdir. GitHub kullanımı isteğe bağlıdır; makale bölüm dizilimi öneridir.

**Kapsam tercihi:** Mevcut proje modelini değiştirmeden iki bağlantılı sayfa ekle: yönergenin aslı ve gereksinim matrisi; makale/kod/grafik özet teslim tasarımı. Gereklilikleri bütün aktif özetlerde tutarlı güncelle; yeni fikri onaylanmış ana kapsam gibi gösterme. Ham kaynak ve eski günlük kayıtlarını koru.

- [x] Paylaşılan metni [gereksinimler sayfasında](project-requirements.md) kaynağıyla koru; zorunlu/öneri/isteğe bağlı ayrımını yap.
- [x] [Makale ve teslim planı](paper-and-delivery-plan.md) oluştur: dört yetkinliğin kanıtları, 10 sayfa bütçesi, bütün sonuçların koddan üretimi, grafik özet ve teslim kontrolleri.
- [x] Ana rehber, ders özeti, deney protokolü, fikirler, denetim ve katalogdaki eski belirsizlikleri güncelle; kontrollü bir yeni araştırma sorusu ekle.
- [x] Bağımsız içerik incelemesi, bağlantı/YAML/katalog ve ham dosya hash kontrolü yap; yeni `query`/`lint` kaydı ekle.

**İnceleme odağı:** GitHub'ı zorunlu yapmamak; bölüm iskeletini öneri olarak korumak; 150–250 kelime hedefini bu iskeletle ilişkilendirmek; veri paylaşımı kısıtının tüm sonuçları üretme yükümlülüğünü kendiliğinden kaldırmadığını belirtmek; henüz ölçülmemiş yüzde/sonuç veya resmi grafik boyutu uydurmamak.

## Cross-Links

- [Proje başlangıç sayfası](exam-timetabling-project.md)
- [Wiki denetimi ve açık noktalar](wiki-audit.md)
- [Ana katalog](../../index.md)

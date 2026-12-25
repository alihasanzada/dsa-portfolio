# DSA Portfolio — 2026

**Fərdi tətbiqi portfolio və mini-case — Variant A** · Python 3

## I. Laboratoriya portfolioları

| Kateqoriya | Mövzu | Kod |
|---|---|---|
| Xətti struktur | Tək istiqamətli bağlı siyahı | [Linked List](part1_labs/01_linked_list/) |
| Rekursiv çeşidləmə | Merge Sort | [Merge Sort](part1_labs/02_recursive_merge_sort.py) |
| Axtarış / həş | Separate Chaining və Open Addressing | [Hash Tables](part1_labs/04_hash_tables/) |
| Qeyri-xətti struktur | İkili Axtarış Ağacı | [BST](part1_labs/05_bst/) |
| Əlavə laboratoriya | Aptek və avtobus növbəsi | [Lab 3](part1_labs/03_lab3/) |

BST portfolionun qeyri-xətti struktur tələbi üçün sonradan əlavə edilmiş nümunədir.
Lab 3 əvvəlki laboratoriya işi olaraq saxlanılıb (orada Python-un deque strukturu istifadə olunur).
Mini-case, BST, Merge Sort və xüsusi həş cədvəllərinin əsas alqoritmləri əl ilə reallaşdırılıb.
Merge Sort faylındakı sorted yalnız testin gözlənilən nəticəsini yoxlayır.

## II. Mini-case: Şəhər Təcili Yardım və Prioritet İdarəetmə Sistemi

### 1. Problem analizi və struktur seçimi

Hər müraciətdə FİN, prioritet (1–10), qeydiyyat vaxtı və şikayət saxlanılır.
Ən böyük prioritet əvvəl seçilir; eyni prioritetdə daha kiçik qeydiyyat vaxtı üstünlük daşıyır.
Xəstə növbədən çıxarıldıqdan sonra da bütün müraciətləri FİN üzrə tapılmalıdır.
Bu, real klinik triaj qaydası deyil, verilənlər strukturlarının tədris simulyasiyasıdır.

- **Sorted Array:** sıralanmış gözləmə massivi, ayrıca tarixçə massivi. İkili axtarışla yerləşdirmə mövqeyi tapılır, lakin elementlərin sürüşdürülməsi xətti vaxt ala bilər. Ən təcili xəstə massivin sonundadır. FİN axtarışı bütün tarixçəni gəzir.
- **Max Heap + Custom Hash Table:** Heap-in kökündə ən təcili xəstə olur; həş cədvəli FİN-i bucket indeksinə çevirir, toqquşmalar separate chaining ilə həll olunur. Load factor 0.75-i keçəndə cədvəl böyüyür.
- **Time-space trade-off:** hər ikisi bütün müraciətləri saxlayır və Θ(m) yaddaş tələb edir. Heap + Hash əlavə bucket və indeks strukturlarına görə daha çox əlavə yaddaş sərf edə bilər; əvəzində böyük verilənlərdə əlavə etmə və FİN axtarışı sürətlənir. Kiçik ölçüdə sıralı massiv daha sadə və bəzən daha sürətli ola bilər.

### 2. Mənbə kodu və sənədləşdirmə

- [emergency_system.py](part2_minicase_variant_a/emergency_system.py) — iki sistem, Max Heap, xüsusi Hash Table və PatientRequest modeli.
- [test_emergency_system.py](part2_minicase_variant_a/test_emergency_system.py) — 8 avtomatik test.
- [benchmark.py](part2_minicase_variant_a/benchmark.py) — ölçmə, CSV və SVG qrafik yaratma.

Əsas funksiyalar: admit_request (qeydiyyat), treat_next (prioritet üzrə qəbul), lookup_fin (tarixçə).
Heap-də push və pop, massivdə ikili axtarış və həş cədvəlində hash/resize əl ilə yazılıb.
Mini-case-də heapq, PriorityQueue, sort, sorted və hazır dict tarixçə strukturu istifadə olunmur.

Python 3 ilə repo kökündən:
```bash
cd part2_minicase_variant_a
python3 -m unittest -v
python3 benchmark.py
```

Digər laboratoriyaları yoxlamaq üçün repo kökündən:
```bash
python3 part1_labs/01_linked_list/linkedlist.py
python3 part1_labs/02_recursive_merge_sort.py
(cd part1_labs/03_lab3 && python3 -m unittest -v)
(cd part1_labs/04_hash_tables && python3 -m unittest -v)
(cd part1_labs/05_bst && python3 -m unittest -v)
```

### 3. Test halları

| Ssenari | Gözlənilən nəticə |
|---|---|
| Boş növbə / olmayan FİN | None / boş siyahı |
| Tək element | Xəstə çıxarılır, tarixçə qalır |
| Eyni FİN və eyni prioritet | Vaxta görə qəbul, hər iki müraciət tarixçədə |
| Mənfi, sıfır və 11 prioritet | ValueError; struktur dəyişmir |
| Artan giriş | 10-dan 1-ə qəbul |
| Azalan giriş | 10-dan 1-ə qəbul |
| Həş toqquşması və resize | Məlumat itkisi yoxdur |
| Təsadüfi 500 giriş | Hər iki sistemin qəbul sırası və tarixçəsi eynidir |

Mini-case: 8/8; BST: 6/6; Lab 3: 6/6; həş laboratoriyası: 8/8.
Merge Sort-un 5 nümunəsi və Linked List nümayişi də uğurla işə salınıb.

### 4. Nəzəri və empirik performans analizi

n — hazırda növbədəki müraciətlər; m — saxlanan bütün müraciətlər;
d — unikal FİN sayı; k — axtarılan FİN-in tarixçə uzunluğu.
FİN uzunluğu sabit qəbul edilir. Aşağı sərhəd Ω, sıx sərhəd Θ, yuxarı sərhəd O ilə göstərilir.

| Əməliyyat | Ən yaxşı (Ω) | Tipik / sıx (Θ) | Ən pis (O) |
|---|---|---|---|
| Sorted Array admit | Ω(log(n+1)) | Θ(n), təsadüfi yerləşdirmə | O(n+1) |
| Sorted Array treat | Ω(1) | Θ(1), amort. | O(n), yaddaş kiçilməsi daxil |
| Sorted Array lookup | Ω(m+1) | Θ(m+1) | O(m+1) |
| Heap+Hash admit | Ω(1) | Θ(log(n+1)) əgər element ağac hündürlüyü qədər qalxır; adətən daha az | O(n+d+1), massiv böyüməsi / resize daxil |
| Heap+Hash treat | Ω(1) | Θ(log(n+1)), kökdən yarpağa enmə halı | O(n+1), yaddaş kiçilməsi daxil; amort. O(log(n+1)) |
| Heap+Hash lookup | Ω(1) | Θ(1+k), yaxşı paylanmış həş | O(d+k+1) |

Heap+Hash əlavə etmənin amortizasiya olunmuş yuxarı sərhədi yaxşı paylanmada O(log(n+1)); həşin yenidən ölçülməsi ayrıca O(d) vaxt ala bilər.
Hər iki sistemin yaddaş mürəkkəbliyi Θ(m+1), nəticə tarixçəsinin qaytarılması Θ(k) əlavə yaddaş tələb edir.

**Ölçmə metodikası:** hər N üçün sabit random seed ilə eyni girişlər yaradılır.
Hər sistem N qeydiyyat, N/2 qəbul və 200 FİN axtarışı (100 mövcud namizəd, 100 olmayan FİN) yerinə yetirir.
Sistemlər 3 dəfə ölçülür, icra sırası növbələşdirilir. Hər mərhələ və ümumi vaxt üçün median götürülür; buna görə mərhələ medianlarının cəmi ümumi medianla tam eyni olmaya bilər.
Taymer perf_counter, vahid ms. Verilənlərin yaradılması, nəticələrin müqayisəsi və qrafik yaradılması ölçmə intervalına daxil deyil.
Hər təkrarda qəbul sırası və tarixçə nəticələrinin bərabərliyi assert ilə yoxlanılır.
Ölçmə mühiti: ChatGPT Linux x86_64 icra mühiti, Python 3.12.16; nəticələr cihazdan asılıdır.

| N | Struktur | Qeydiyyat (ms) | Qəbul (ms) | Axtarış (ms) | Ümumi (ms) |
|---:|---|---:|---:|---:|---:|
| 1000 | Heap + Hash | 2.60 | 1.74 | 0.19 | 5.13 |
| 1000 | Sorted Array | 1.69 | 0.02 | 2.70 | 4.40 |
| 10000 | Heap + Hash | 22.53 | 21.45 | 0.23 | 44.12 |
| 10000 | Sorted Array | 26.32 | 0.37 | 28.20 | 55.18 |
| 100000 | Heap + Hash | 280.50 | 303.89 | 1.50 | 587.39 |
| 100000 | Sorted Array | 812.97 | 2.66 | 458.39 | 1271.73 |

![Ümumi icra müddəti qrafiki](part2_minicase_variant_a/benchmark.svg)

[Ölçmələrin CSV faylı](part2_minicase_variant_a/benchmark.csv).

1000 müraciətdə Sorted Array ümumi ölçmədə bir qədər sürətlidir. 10000 və 100000 müraciətdə Heap + Hash üstünlük göstərir; 100000-də təxminən 2.17 dəfə sürətlidir. Sorted Array-dən xəstə çıxarma sürətlidir, lakin qeydiyyat və xətti tarixçə axtarışı böyük N-də daha bahalıdır. Bu nəticə seçilmiş əməliyyat nisbətinə aiddir, bütün iş yükləri üçün eyni üstünlük zəmanəti deyil.

### 5. Texniki refleksiya və AI şəffaflığı

**Texniki refleksiya:** əvvəlcə sıralı massiv növbədən çıxarılan müraciətlərin tarixçəsini itirirdi, həşli variant isə saxlayırdı. Beləliklə müqayisə eyni nəticələri vermirdi. Sıralı massiv üçün ayrıca tarixçə siyahısı əlavə edildi və iki variantın nəticələrinin bərabərliyi testlə yoxlanıldı. Prioritet 0 da səhvən qəbul edilirdi; hər iki sistemdə 1–10 aralığı yoxlanılır. Köhnə benchmark 100000 ölçüsündə massivi buraxırdı; indi bütün ölçülər tamamlanıb. Fərqli FİN sayı əsasında həş cədvəli böyüdülür, təkrarlanan müraciətlər lüzumsuz resize yaratmır.

N > 10^7 olduqda prioritet yalnız 10 dəyər aldığı üçün 10 FIFO növbəsi də nəzərdən keçirilə bilər (qeydiyyat vaxtı giriş ardıcıllığına uyğundursa). Növbələr sabit sayda olduğundan maksimum prioritetin aşkarlanması O(1)-dir. Tarixçə üçün RAM əvəzinə diskdə indekslənmiş verilənlər bazası, keş, paket emalı və məlumatların bölünməsi istifadə oluna bilər. Paralel müraciətlərdə sinxronizasiya və davamlı saxlanma tələb olunur.

**AI şəffaflıq bəyanatı:** ChatGPT bu portfolionun yoxlanılması və tamamlanmasında istifadə edilib: kodun təhlili, çatışmayan BST nümunəsinin yazılması, tarixçənin düzəldilməsi, giriş validasiyası, testlərin hazırlanması, benchmark və sənədləşdirmə. Son dəyişikliklərin kodunu və sənədlərini ChatGPT hazırlayıb, test və ölçmələri öz icra mühitində işə salıb. Tələbə təhvil verməzdən əvvəl xüsusilə push, pop, lookup_fin və BST search funksiyalarını özü oxuyub izah etməyə hazırlaşmalıdır.

İstifadə olunan sorğulardan:
- “Həmin github reponu falan yoxla gör gər şey qaydasındadı və bütün kodlar ordadı?”
- “Onda o boslqulari da tez bir zamanda hell edekde vaxt azdi. Tam hazır olsun bu portfolio mini case falan”

İlk sorğu ilə birlikdə 10 ballıq rubrikanın tam mətni və repozitoriya linki təqdim olunub.

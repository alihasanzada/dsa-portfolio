# DSA Portfolio (2026)

## I Hissə: Praktik Kodlaşdırma Portfoliosu
- `part1_labs/01_linked_list/` — VSA1-Lab1-LinkedList (xətti struktur)
- `part1_labs/02_recursive_merge_sort.py` — Rekursiv Merge Sort (çeşidləmə alqoritmi)
- `part1_labs/03_lab3/` — VSA-Lab-3
- `part1_labs/04_hash_tables/` — VSA-LAB4-Ali-Murad (heş strukturu)

## II Hissə: Mini-Case (Variant A — Şəhər Təcili Yardım və Prioritet İdarəetmə Sistemi)

### 1. Problem Analizi və Struktur Seçimi
Max-Heap (`O(log N)`) + `CustomHashTable` (Separate Chaining, orta halda `O(1)`) kombinasiyası sıralı massiv + xətti axtarışa nisbətən əlavə yaddaş sərfi müqabilində böyük `N` dəyərlərində kəskin sürət üstünlüyü verir.

### 2. Mənbə Kodu və Sənədləşdirmə
Hazır `heapq`, `PriorityQueue` və ya `sort()` kitabxanalarından istifadə edilmədən alqoritmlər `part2_minicase_variant_a/emergency_system.py` daxilində sıfırdan reallaşdırılıb.

### 3. Test Halları (Unit & Edge Cases)
`part2_minicase_variant_a/test_emergency_system.py` daxilində 6+ ssenari yoxlanılır: boş struktur, tək element, təkrarlanan FİN/prioritet (FIFO vaxt qaydası), sıfır/mənfi sərhəd dəyərlər, artıq sıralanmış və tərs sıralanmış girişlər.

### 4. Nəzəri və Empirik Performans Analizi
- **Max-Heap + CustomHashTable:** `admit_request` — O: `O(log N)` / Ω: `O(1)` / Θ: `O(log N)`; `treat_next` — O: `O(log N)` / Ω: `O(1)` / Θ: `O(log N)`; `lookup_fin` — O: `O(N)` / Ω: `O(1)` / Θ: `O(1)`.
- **SortedArray:** `admit_request` — O: `O(N)` / Ω: `O(1)` / Θ: `O(N)`; `treat_next` — `O(1)`; `lookup_fin` — O: `O(N)` / Ω: `O(1)` / Θ: `O(N)`.

| N | Heap+Hash (ms) | SortedArray (ms) |
|---|---:|---:|
| 1000 | 13.80 ms | 47.42 ms |
| 10000 | 159.27 ms | 5770.48 ms |
| 100000 | 2357.56 ms | SKIP |

### 5. Təhvil Qeydləri
GitHub repozitoriyası: `https://github.com/alihasanzada/dsa-portfolio`

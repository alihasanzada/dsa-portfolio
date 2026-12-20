# Laboratoriya işi № 3 — Növbə və prioritetli növbə

**Qarabağ Universiteti — Mühəndislik fakültəsi**  
**Fənn:** Verilənlərin strukturu və alqoritmlər  
**Tələbə:** Əli Həsənov  
**Qrup:** KOM25  
**Müəllim:** Şamil Hümbətov  
**Tələbə ID:** (tələbə əlavə etməlidir)  
**Təqdim etmə tarixi:** (faktiki təqdim etmə tarixi əlavə edilməlidir)

## Məqsədlər

FIFO növbəsini və iki növbə vasitəsilə sosial prioriteti modelləşdirmək, element əlavə etmək, çıxarmaq və siyahını göstərmək.

## Problemin təhlili

### Məsələ 1 — Aptekdə növbə

- Giriş: müştərinin adı və dərman adı (mətn).
- Çıxış: xidmət göstərilən müştəri və qalan növbə.
- Struktur: Python `collections.deque`; yeni müştəri sona əlavə edilir, ilk müştəri başdan çıxarılır.
- Boş növbədən çıxarma zamanı xəbərdarlıq göstərilir.

### Məsələ 2 — Avtobus dayanacağında növbə və prioritet

- Giriş: sərnişinin adı (mətn), yaşı (mənfi olmayan tam ədəd; düzgün giriş qəbul edilir).
- Çıxış: avtobusa minən sərnişin və minmə sırasına görə növbə.
- Struktur: iki `deque` — prioritet və normal növbə.
- Yaş > 65 olduqda prioritet növbə, əks halda normal növbə seçilir. Hər növbə daxilində FIFO qorunur. Hər iki növbə boş olduqda xəbərdarlıq göstərilir.

## Alqoritm və psevdokod

### Məsələ 1

```text
ADD_CUSTOMER(ad, dərman):
    növbənin sonuna (ad, dərman) əlavə et

SERVE_CUSTOMER():
    ƏGƏR növbə boşdursa:
        "Növbə boşdur" göstər və dayan
    ƏKS HALDA:
        ilk müştərini çıxar və göstər

SHOW_QUEUE():
    növbədəki hər müştərini sıra ilə göstər
```

### Məsələ 2

```text
ADD_PASSENGER(ad, yaş):
    ƏGƏR yaş > 65:
        prioritet növbənin sonuna əlavə et
    ƏKS HALDA:
        normal növbənin sonuna əlavə et

BOARD_PASSENGER():
    ƏGƏR prioritet növbə boş deyil:
        prioritet növbənin ilk sərnişinini çıxar və göstər
    ƏKS HALDA ƏGƏR normal növbə boş deyil:
        normal növbənin ilk sərnişinini çıxar və göstər
    ƏKS HALDA:
        "Növbə boşdur" göstər

SHOW_QUEUE():
    əvvəl prioritet, sonra normal növbəni göstər
```

## Blok-sxemlər

### Aptek — əlavə etmə və xidmət

```mermaid
flowchart TD
    A([Başla]) --> B[/Ad və dərman/]
    B --> C[Sona əlavə et]
    C --> D[/Növbəni göstər/]
    D --> E{Növbə boşdur?}
    E -- Bəli --> F[/Boş növbə mesajı/]
    E -- Xeyr --> G[İlk müştərini çıxar]
    G --> H[/Xidmət və qalan növbəni göstər/]
    F --> I([Bitir])
    H --> I
```

### Avtobus — sərnişin əlavə etmə

```mermaid
flowchart TD
    A([Başla]) --> B[/Ad və yaş/]
    B --> C{Yaş 65-dən böyükdür?}
    C -- Bəli --> D[Prioritet növbənin sonuna əlavə et]
    C -- Xeyr --> E[Normal növbənin sonuna əlavə et]
    D --> F[/Növbələri göstər/]
    E --> F
    F --> G([Bitir])
```

### Avtobus — sərnişinin minməsi

```mermaid
flowchart TD
    A([Başla]) --> B{Prioritet növbə boşdur?}
    B -- Xeyr --> C[Prioritet növbənin başından çıxar]
    B -- Bəli --> D{Normal növbə boşdur?}
    D -- Xeyr --> E[Normal növbənin başından çıxar]
    D -- Bəli --> F[/Boş növbə mesajı/]
    C --> G[/Minən sərnişini göstər/]
    E --> G
    F --> H([Bitir])
    G --> H
```

## Proqramlaşdırma

- [task1.py](task1.py): aptek növbəsi, `add_customer`, `serve_customer`, `show_queue`.
- [task2.py](task2.py): avtobus növbəsi, `add_passenger`, `board_passenger`, `show_queue`.
- [test_lab.py](test_lab.py): avtomatik testlər.

Python 3 ilə işlətmək üçün:

```bash
python3 task1.py
python3 task2.py
python3 -m unittest -v test_lab.py
```

## Nəticələr və test

Aptek nümunəsi:

```text
Aptek növbəsi:
Aysel - Vitamin C
Murad - Parasetamol
Nigar - Maqnezium
Xidmət göstərildi: Aysel - Vitamin C
Aptek növbəsi:
Murad - Parasetamol
Nigar - Maqnezium
```

Avtobus nümunəsi:

```text
Avtobus növbəsi (minmə sırası):
Əhməd - 70 yaş (prioritet)
Fatma - 66 yaş (prioritet)
Murad - 20 yaş (normal)
Nigar - 65 yaş (normal)
Avtobusa mindi: Əhməd - 70 yaş
Avtobusa mindi: Fatma - 66 yaş
Avtobusa mindi: Murad - 20 yaş
Avtobusa mindi: Nigar - 65 yaş
Növbə boşdur.
```

| Test | Gözlənilən nəticə | Faktiki nəticə |
|---|---|---|
| Aptek FIFO | A, sonra B çıxarılır | Uğurlu |
| Aptek boş növbə | None, xəbərdarlıq | Uğurlu |
| Aptek siyahı | Sıra qorunur, növbə dəyişmir | Uğurlu |
| Avtobus prioritet, FIFO, yaş sərhədi | 70, 66, 20, 65 yaş sırası | Uğurlu |
| Avtobus boş növbə | None, xəbərdarlıq | Uğurlu |
| Avtobus siyahı | Prioritet əvvəl göstərilir, növbə dəyişmir | Uğurlu |

Avtomatik testlərin nəticəsi: 6/6 uğurlu.

## Müzakirə və nəticə

Aptekdə klassik FIFO, avtobusda isə iki FIFO növbəsi ilə prioritet təmin edilir. `append()` sona əlavə edir, `popleft()` başdan çıxarır. Hər iki əməliyyat O(1), bütün növbəni göstərmək isə O(n) zaman mürəkkəbliyinə malikdir. Yaddaş mürəkkəbliyi O(n)-dir. Boş növbə yoxlanaraq `IndexError` qarşısı alınır. 65 yaş sərhədi tapşırığın şərtinə uyğun olaraq normal növbəyə aid edilir. Gələcəkdə interaktiv menyu, girişlərin yoxlanılması və gözləmə müddətinə görə ədalətli prioritet əlavə oluna bilər.

## Müəllim rəyi

| Meyar | Faiz | Müəllim rəyi |
|---|---:|---|
| Problemin təhlili | 10% | |
| Alqoritm və blok-sxem | 20% | |
| Kodlaşdırma və funksionallıq | 30% | |
| Hesabatın keyfiyyəti | 20% | |
| Müzakirə və nəticə | 20% | |

Şərhlər: ___________________________

from dataclasses import dataclass
from typing import List, Optional, Tuple


@dataclass(frozen=True)
class PatientRequest:
    fin: str
    priority: int
    timestamp: int
    complaint: str


def validate(req: PatientRequest) -> None:
    if not isinstance(req.priority, int) or not 1 <= req.priority <= 10:
        raise ValueError("Prioritet 1-10 araliginda olmalidir.")


def higher(a: PatientRequest, b: PatientRequest) -> bool:
    # Eyni prioritetdə daha əvvəl qeydiyyata alınan üstün sayılır.
    return (a.priority, -a.timestamp) > (b.priority, -b.timestamp)


class CustomHashTable:
    """Separate chaining: hər indeksdə FİN və tarixçə cütlərinin siyahısı."""
    def __init__(self, initial_capacity: int = 16) -> None:
        self.capacity = max(4, initial_capacity)
        self.buckets: List[List[Tuple[str, List[PatientRequest]]]] = [
            [] for _ in range(self.capacity)
        ]
        self.size = 0  # fərqli FİN sayı

    def _hash(self, key: str) -> int:
        h = 2166136261
        for ch in key:
            h ^= ord(ch)
            h = (h * 16777619) & 0xFFFFFFFF
        return h % self.capacity

    def _resize(self) -> None:
        old = self.buckets
        self.capacity *= 2
        self.buckets = [[] for _ in range(self.capacity)]
        # Mövcud tarixçə siyahılarını köçürmürük, yalnız yeni indeksə yerləşdiririk.
        for bucket in old:
            for key, records in bucket:
                self.buckets[self._hash(key)].append((key, records))

    def insert(self, key: str, record: PatientRequest) -> None:
        idx = self._hash(key)
        for k, records in self.buckets[idx]:
            if k == key:
                records.append(record)
                return
        if (self.size + 1) / self.capacity > 0.75:
            self._resize()
            idx = self._hash(key)
        self.buckets[idx].append((key, [record]))
        self.size += 1

    def get_history(self, key: str) -> List[PatientRequest]:
        for k, records in self.buckets[self._hash(key)]:
            if k == key:
                return list(records)
        return []


class EmergencyMaxHeap:
    def __init__(self) -> None:
        self.heap: List[PatientRequest] = []

    def push(self, item: PatientRequest) -> None:
        self.heap.append(item)
        i = len(self.heap) - 1
        # Yeni elementi valideyni ilə müqayisə edərək yuxarı qaldır.
        while i > 0:
            p = (i - 1) // 2
            if not higher(self.heap[i], self.heap[p]):
                break
            self.heap[i], self.heap[p] = self.heap[p], self.heap[i]
            i = p

    def pop(self) -> Optional[PatientRequest]:
        if not self.heap:
            return None
        top = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            i = 0
            n = len(self.heap)
            # Kökdən başlayaraq daha üstün övladla yer dəyiş.
            while True:
                best = i
                left, right = 2 * i + 1, 2 * i + 2
                if left < n and higher(self.heap[left], self.heap[best]):
                    best = left
                if right < n and higher(self.heap[right], self.heap[best]):
                    best = right
                if best == i:
                    break
                self.heap[i], self.heap[best] = self.heap[best], self.heap[i]
                i = best
        return top


class TriageHeapHashSystem:
    def __init__(self) -> None:
        self.queue = EmergencyMaxHeap()
        self.history = CustomHashTable()

    def admit_request(self, req: PatientRequest) -> None:
        validate(req)
        self.queue.push(req)
        self.history.insert(req.fin, req)

    def treat_next(self) -> Optional[PatientRequest]:
        return self.queue.pop()

    def lookup_fin(self, fin: str) -> List[PatientRequest]:
        return self.history.get_history(fin)


class SortedArrayTriageSystem:
    def __init__(self) -> None:
        self.items: List[PatientRequest] = []
        self.history: List[PatientRequest] = []

    def admit_request(self, req: PatientRequest) -> None:
        validate(req)
        # İkili axtarışla mövqeyi tapırıq; list.insert yenə O(n) sürüşdürür.
        lo, hi = 0, len(self.items)
        while lo < hi:
            mid = (lo + hi) // 2
            if higher(req, self.items[mid]):
                lo = mid + 1
            else:
                hi = mid
        self.items.insert(lo, req)
        self.history.append(req)

    def treat_next(self) -> Optional[PatientRequest]:
        return self.items.pop() if self.items else None

    def lookup_fin(self, fin: str) -> List[PatientRequest]:
        # Növbədən çıxarılan xəstələrin tarixçəsi də saxlanılır.
        return [req for req in self.history if req.fin == fin]

from dataclasses import dataclass
from typing import List, Optional, Tuple

@dataclass
class PatientRequest:
    fin: str
    priority: int
    timestamp: int
    complaint: str

class CustomHashTable:
    def __init__(self, initial_capacity: int = 16, max_load_factor: float = 0.75) -> None:
        self.capacity = max(4, initial_capacity)
        self.max_load_factor = max_load_factor
        self.buckets: List[List[Tuple[str, List[PatientRequest]]]] = [[] for _ in range(self.capacity)]
        self.size = 0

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
        self.size = 0
        for b in old:
            for k, recs in b:
                for r in recs:
                    self.insert(k, r)

    def insert(self, key: str, record: PatientRequest) -> None:
        if (self.size + 1) / self.capacity > self.max_load_factor:
            self._resize()
        idx = self._hash(key)
        for pair in self.buckets[idx]:
            if pair[0] == key:
                pair[1].append(record)
                self.size += 1
                return
        self.buckets[idx].append((key, [record]))
        self.size += 1

    def get_history(self, key: str) -> List[PatientRequest]:
        idx = self._hash(key)
        for k, recs in self.buckets[idx]:
            if k == key:
                return list(recs)
        return []

class EmergencyMaxHeap:
    def __init__(self) -> None:
        self.heap: List[PatientRequest] = []

    @staticmethod
    def _higher(a: PatientRequest, b: PatientRequest) -> bool:
        return (a.priority > b.priority) if a.priority != b.priority else (a.timestamp < b.timestamp)

    def push(self, item: PatientRequest) -> None:
        self.heap.append(item)
        i = len(self.heap) - 1
        while i > 0:
            p = (i - 1) // 2
            if self._higher(self.heap[i], self.heap[p]):
                self.heap[i], self.heap[p] = self.heap[p], self.heap[i]
                i = p
            else:
                break

    def pop(self) -> Optional[PatientRequest]:
        if not self.heap:
            return None
        top = self.heap[0]
        last = self.heap.pop()
        if self.heap:
            self.heap[0] = last
            i = 0
            n = len(self.heap)
            while True:
                best = i
                l, r = 2 * i + 1, 2 * i + 2
                if l < n and self._higher(self.heap[l], self.heap[best]): best = l
                if r < n and self._higher(self.heap[r], self.heap[best]): best = r
                if best != i:
                    self.heap[i], self.heap[best] = self.heap[best], self.heap[i]
                    i = best
                else:
                    break
        return top

class TriageHeapHashSystem:
    def __init__(self) -> None:
        self.queue = EmergencyMaxHeap()
        self.history = CustomHashTable()

    def admit_request(self, req: PatientRequest) -> None:
        if not (0 <= req.priority <= 10):
            raise ValueError("Prioritet 0-10 araliginda olmalidir.")
        self.queue.push(req)
        self.history.insert(req.fin, req)

    def treat_next(self) -> Optional[PatientRequest]:
        return self.queue.pop()

    def lookup_fin(self, fin: str) -> List[PatientRequest]:
        return self.history.get_history(fin)

class SortedArrayTriageSystem:
    def __init__(self) -> None:
        self.items: List[PatientRequest] = []

    def admit_request(self, req: PatientRequest) -> None:
        pos = 0
        while pos < len(self.items):
            cur = self.items[pos]
            if cur.priority < req.priority or (cur.priority == req.priority and cur.timestamp > req.timestamp):
                pos += 1
            else:
                break
        self.items.insert(pos, req)

    def treat_next(self) -> Optional[PatientRequest]:
        return self.items.pop() if self.items else None

    def lookup_fin(self, fin: str) -> List[PatientRequest]:
        return [x for x in self.items if x.fin == fin]

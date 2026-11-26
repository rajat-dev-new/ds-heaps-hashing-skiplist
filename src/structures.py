"""Min Binary Heap, Consistent Hashing Ring, and Bloom Filter."""

from bisect import bisect_right
import hashlib
from typing import Generic, TypeVar

T = TypeVar("T")


class MinHeap(Generic[T]):
    """Array-backed Min-Heap with O(log N) push/pop and O(1) peek."""

    def __init__(self) -> None:
        self._data: list[T] = []

    def __len__(self) -> int:
        return len(self._data)

    def peek(self) -> T:
        if not self._data:
            raise IndexError("Heap is empty")
        return self._data[0]

    def push(self, item: T) -> None:
        self._data.append(item)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> T:
        if not self._data:
            raise IndexError("Heap is empty")
        top = self._data[0]
        last = self._data.pop()
        if self._data:
            self._data[0] = last
            self._sift_down(0)
        return top

    def _sift_up(self, idx: int) -> None:
        while idx > 0:
            parent = (idx - 1) // 2
            if self._data[idx] < self._data[parent]:  # type: ignore[operator]
                self._data[idx], self._data[parent] = self._data[parent], self._data[idx]
                idx = parent
            else:
                break

    def _sift_down(self, idx: int) -> None:
        n = len(self._data)
        while True:
            smallest = idx
            left, right = 2 * idx + 1, 2 * idx + 2
            if left < n and self._data[left] < self._data[smallest]:  # type: ignore[operator]
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:  # type: ignore[operator]
                smallest = right
            if smallest == idx:
                break
            self._data[idx], self._data[smallest] = self._data[smallest], self._data[idx]
            idx = smallest


class ConsistentHashRing:
    """Consistent hash ring with virtual nodes for balanced shard distribution."""

    def __init__(self, replicas: int = 100) -> None:
        self.replicas = replicas
        self._ring: dict[int, str] = {}
        self._sorted_keys: list[int] = []

    @staticmethod
    def _hash(key: str) -> int:
        return int(hashlib.md5(key.encode("utf-8")).hexdigest(), 16)

    def add_node(self, node: str) -> None:
        for i in range(self.replicas):
            h = self._hash(f"{node}#{i}")
            self._ring[h] = node
            self._sorted_keys.append(h)
        self._sorted_keys.sort()

    def remove_node(self, node: str) -> None:
        for i in range(self.replicas):
            h = self._hash(f"{node}#{i}")
            self._ring.pop(h, None)
        self._sorted_keys = sorted(self._ring.keys())

    def get_node(self, item_key: str) -> str | None:
        if not self._ring:
            return None
        h = self._hash(item_key)
        idx = bisect_right(self._sorted_keys, h) % len(self._sorted_keys)
        return self._ring[self._sorted_keys[idx]]


class BloomFilter:
    """Space-efficient probabilistic set with zero false negatives."""

    def __init__(self, size: int = 1024, hash_count: int = 4) -> None:
        self.size = size
        self.hash_count = hash_count
        self._bits = [False] * size

    def _hashes(self, item: str) -> list[int]:
        out: list[int] = []
        for seed in range(self.hash_count):
            digest = hashlib.sha256(f"{seed}:{item}".encode("utf-8")).hexdigest()
            out.append(int(digest, 16) % self.size)
        return out

    def add(self, item: str) -> None:
        for pos in self._hashes(item):
            self._bits[pos] = True

    def might_contain(self, item: str) -> bool:
        return all(self._bits[pos] for pos in self._hashes(item))

import unittest
from src.structures import BloomFilter, ConsistentHashRing, MinHeap


class TestDistributedStructures(unittest.TestCase):
    def test_min_heap_ordering(self) -> None:
        heap: MinHeap[int] = MinHeap()
        for val in [15, 3, 9, 1, 20]:
            heap.push(val)
        self.assertEqual([heap.pop() for _ in range(5)], [1, 3, 9, 15, 20])

    def test_consistent_hash_ring_minimal_remapping(self) -> None:
        ring = ConsistentHashRing(replicas=50)
        for node in ["redis-a", "redis-b", "redis-c"]:
            ring.add_node(node)
        keys = [f"user:{i}" for i in range(100)]
        before = {k: ring.get_node(k) for k in keys}
        ring.add_node("redis-d")
        after = {k: ring.get_node(k) for k in keys}
        unchanged = sum(1 for k in keys if before[k] == after[k])
        self.assertGreater(unchanged, 50)  # Most keys stay mapped to existing shards

    def test_bloom_filter_no_false_negatives(self) -> None:
        bf = BloomFilter(size=512, hash_count=4)
        bf.add("token_abc")
        bf.add("token_xyz")
        self.assertTrue(bf.might_contain("token_abc"))
        self.assertTrue(bf.might_contain("token_xyz"))


if __name__ == "__main__":
    unittest.main()

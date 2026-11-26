# Distributed Systems Data Structures: Binary Heap, Consistent Hashing & Bloom Filter

> Practical Python 3.12+ implementations and architectural explanations of data structures powering priority schedulers, Redis/cache sharding rings, and probabilistic membership filters.

[![Python 3.12+](https://img.shields.io/badge/Python-3.12+-3776AB?logo=python&logoColor=white)](https://python.org)
[![Tests](https://img.shields.io/badge/unittest-passing-22c55e)](https://docs.python.org/3/library/unittest.html)

## Concepts Explained

| Structure | Core Mechanism | Complexity | Real-World Usage |
| :--- | :--- | :--- | :--- |
| **Min Binary Heap** | Complete binary tree in flat array (`2i+1`, `2i+2`) | $O(\log N)$ push/pop, $O(1)$ peek | Task schedulers, Dijkstra's queue |
| **Consistent Hash Ring** | Virtual nodes mapped onto $[0, 2^{32})$ circle + binary search | $O(\log(V \cdot N))$ lookup | Distributed Redis/DynamoDB sharding |
| **Bloom Filter** | $k$ independent hashes over a bit array | $O(k)$ add/check, zero false negatives | Avoiding expensive DB/disk lookups |

## Why Consistent Hashing Matters
With naive `hash(key) % N`, adding or removing 1 cache node remaps nearly **100%** of keys. With a **Consistent Hash Ring + Virtual Nodes**, adding a node only remaps ~$\frac{1}{N}$ of keys, preventing cache stampedes.

## Run Tests

```bash
python3 -m unittest discover -s tests -v
```

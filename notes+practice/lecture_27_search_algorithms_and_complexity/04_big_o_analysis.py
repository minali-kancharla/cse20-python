def access_by_index(items, index):
    """O(1): Direct index lookup in a Python list."""
    return items[index]


def traverse_list(items):
    """O(n): Visits every element once."""
    visited = 0
    for _ in items:
        visited += 1
    return visited


def linear_search(items, target):
    """O(n): Scans sequentially up to n elements."""
    comparisons = 0
    for idx, item in enumerate(items):
        comparisons += 1
        if item == target:
            return idx, comparisons
    return -1, comparisons


def check_key_in_dict(lookup_dict, key):
    """O(1) average: Hash table lookup."""
    return key in lookup_dict


def pairwise_comparisons(items):
    """O(n^2): Nested loops comparing every element with every other element."""
    comparisons = 0
    n = len(items)
    for i in range(n):
        for j in range(n):
            if i != j:
                comparisons += 1
                _ = (items[i], items[j])
    return comparisons


def benchmark_growth():
    """Shows how operation counts scale as input size n grows."""
    sizes = [10, 50, 100]
    print(f"{'n':>5} | {'O(1) idx':>8} | {'O(n) trav':>9} | {'O(n) search':>11} | {'O(1) dict':>9} | {'O(n^2) pairs':>12}")
    print("-" * 70)

    for n in sizes:
        data = list(range(n))
        lookup = {x: True for x in data}

        idx_ops = 1
        trav_ops = traverse_list(data)
        _, search_ops = linear_search(data, -1)  # worst case: target absent
        dict_ops = 1 if check_key_in_dict(lookup, n - 1) else 1
        pair_ops = pairwise_comparisons(data)

        print(f"{n:>5} | {idx_ops:>8} | {trav_ops:>9} | {search_ops:>11} | {dict_ops:>9} | {pair_ops:>12}")


if __name__ == "__main__":
    sample_list = ["a", "b", "c", "d", "e"]
    sample_dict = {val: idx for idx, val in enumerate(sample_list)}

    print("1. Index access (O(1)):", access_by_index(sample_list, 2))
    print("2. Traverse list (O(n)):", traverse_list(sample_list), "elements visited")
    print("3. Linear search (O(n)):", linear_search(sample_list, "d"))
    print("4. Key in dict (O(1) avg):", check_key_in_dict(sample_dict, "c"))
    print("5. Nested pair loop (O(n^2)):", pairwise_comparisons(sample_list), "comparisons")
    print()
    benchmark_growth()
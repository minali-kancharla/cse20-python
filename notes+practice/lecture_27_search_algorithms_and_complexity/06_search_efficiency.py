def linear_search_all(items, target):
    matches = []
    comparisons = 0
    for idx, item in enumerate(items):
        comparisons += 1
        if item == target:
            matches.append(idx)
    return matches, comparisons


def build_index_with_ops(items):
    index = {}
    ops = 0
    for idx, item in enumerate(items):
        ops += 1
        index.setdefault(item, []).append(idx)
    return index, ops


words = [
    "apple", "banana", "cherry", "apple", "date",
    "banana", "elderberry", "apple", "fig", "banana"
]
targets = ["apple", "banana", "fig", "kiwi"]

# 1. Repeated linear searches (scanning full list for each target)
total_linear_comparisons = 0
for target in targets:
    matches, comps = linear_search_all(words, target)
    total_linear_comparisons += comps
    print(f"[Linear]  '{target}' -> {matches} ({comps} comparisons)")

# 2. Build dictionary index once, then look up each target
word_index, build_ops = build_index_with_ops(words)
lookup_ops = 0
for target in targets:
    lookup_ops += 1
    matches = word_index.get(target, [])
    print(f"[Dict]    '{target}' -> {matches} (1 hash lookup)")

print("\nSummary:")
print(f"Total linear search comparisons across {len(targets)} queries: {total_linear_comparisons}")
print(f"Dictionary build operations: {build_ops} + lookup operations: {lookup_ops} = {build_ops + lookup_ops}")
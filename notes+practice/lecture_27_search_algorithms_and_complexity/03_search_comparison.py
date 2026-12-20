def linear_search_with_comparisons(items, target):
    comparisons = 0
    for index, item in enumerate(items):
        comparisons += 1
        if item == target:
            return index, comparisons
    return -1, comparisons


sample = [10, 20, 30, 40, 50, 60, 70]

print("Beginning (10):", linear_search_with_comparisons(sample, 10))
print("Middle    (40):", linear_search_with_comparisons(sample, 40))
print("End       (70):", linear_search_with_comparisons(sample, 70))
print("Missing   (99):", linear_search_with_comparisons(sample, 99))
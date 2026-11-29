"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    result = lst.copy()  # Do not change the original list.

    for end in range(len(result) - 1, 0, -1):
        swapped = False

        for index in range(end):
            # Swap only when the left value is greater. Equal values
            # remain in their original relative order.
            if result[index] > result[index + 1]:
                result[index], result[index + 1] = (
                    result[index + 1],
                    result[index],
                )
                swapped = True

        # If no swaps occurred, the list was already sorted.
        if not swapped:
            break

    return result


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # An empty list or a single item is already sorted.
    if len(lst) <= 1:
        return lst.copy()

    midpoint = len(lst) // 2

    # Recursively sort each half before merging them.
    left = merge_sort(lst[:midpoint])
    right = merge_sort(lst[midpoint:])

    return merge(left, right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    result = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        # Choose the left item on a tie. This keeps equal items
        # in their original relative order.
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    # One half may still contain items after the other is exhausted.
    result.extend(left[left_index:])
    result.extend(right[right_index:])

    return result


class ContentItem:
    """A streaming title compared by rating rather than by title."""

    def __init__(self, title, rating):
        self.title = title
        self.rating = rating

    def __gt__(self, other):
        return self.rating > other.rating

    def __le__(self, other):
        return self.rating <= other.rating

    def __repr__(self):
        return f"{self.title} (rating: {self.rating})"


def display_sort_results(original):
    """Display both results and check them against Python's sorted()."""
    bubble_result = bubble_sort(original)
    merge_result = merge_sort(original)

    print(f"Original:   {original}")
    print(f"Bubble Sort: {bubble_result}")
    print(f"Merge Sort:  {merge_result}")
    print(f"Results match: {bubble_result == merge_result}")

    # These checks also verify that neither algorithm changed the input.
    assert bubble_result == sorted(original)
    assert merge_result == sorted(original)


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    dataset_1 = [42, 7, 23, 81, 15, 64, 3, 36]
    original_1 = dataset_1.copy()
    display_sort_results(dataset_1)
    assert dataset_1 == original_1

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    # This dataset is mostly sorted, unlike Dataset #1.
    dataset_2 = [15, 20, 25, 30, 28, 35, 40, 38]
    original_2 = dataset_2.copy()
    display_sort_results(dataset_2)
    assert dataset_2 == original_2

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    edge_cases = [
        ("Empty list", [], "There are no values to rearrange."),
        ("Single element", [5], "One value is already sorted."),
        (
            "Already sorted",
            [1, 2, 3, 4],
            "Bubble Sort stops after a pass with no swaps.",
        ),
        (
            "Reverse sorted",
            [4, 3, 2, 1],
            "Bubble Sort needs many swaps; Merge Sort still divides and merges.",
        ),
        (
            "Duplicate values",
            [3, 1, 3, 2, 1],
            "Equal values remain in their original relative order.",
        ),
    ]

    for name, values, explanation in edge_cases:
        print(f"\n{name}:")
        display_sort_results(values)
        print(f"Explanation: {explanation}")

    print("\n=== REAL-WORLD EXAMPLE: STREAMING CONTENT ===")

    # These titles are compared by rating. The two titles rated 8.5
    # should stay in their original order after either stable sort.
    recommendations = [
        ContentItem("Nature Documentary", 8.5),
        ContentItem("Cooking Show", 7.2),
        ContentItem("Mystery Series", 8.5),
        ContentItem("Live Sports Replay", 9.1),
    ]

    bubble_recommendations = bubble_sort(recommendations)
    merge_recommendations = merge_sort(recommendations)

    print(f"Original:   {recommendations}")
    print(f"Bubble Sort: {bubble_recommendations}")
    print(f"Merge Sort:  {merge_recommendations}")

    # Check the actual title order, not just the numeric ratings.
    expected_titles = [
        "Cooking Show",
        "Nature Documentary",
        "Mystery Series",
        "Live Sports Replay",
    ]
    assert [item.title for item in bubble_recommendations] == expected_titles
    assert [item.title for item in merge_recommendations] == expected_titles
    print("Stability check passed: equally rated titles kept their order.")

    print("\n=== PERFORMANCE COMPARISON ===")
    print("Bubble Sort: O(n) best case with early exit; O(n²) average/worst case.")
    print("Merge Sort:  O(n log n) in best, average, and worst cases.")
    print("Merge Sort uses O(n) additional space for merging.")
    print(
        "For massive content lists, Merge Sort generally scales better; "
        "Bubble Sort is most useful here for small or nearly sorted lists."
    )


if __name__ == "__main__":
    main()
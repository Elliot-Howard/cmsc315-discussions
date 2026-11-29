# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

## Implementation

I implemented Bubble Sort by copying the input list, comparing adjacent values, and swapping values that were out of order. I added an early exit so the algorithm stopped when a pass made no swaps.

I implemented Merge Sort recursively. The algorithm divided a list into halves, sorted each half, and merged the sorted halves. During merging, it selected the left item first when values were equal. Bubble Sort also left equal values in place rather than swapping them. These choices preserved the relative order of equal items.

## Datasets and Edge Cases

I used an unsorted dataset of eight values and a second dataset of eight mostly sorted values. I displayed the original list and the results from both algorithms for each dataset. I also included empty, single-element, already sorted, reverse-sorted, and duplicate-value lists. The program compared the numeric results with Python's `sorted()` function and used assertions to check them.

## Real-World Example

I created a streaming-content example in which titles were sorted by rating. Two titles had the same rating, allowing the program to check whether they stayed in their original relative order. This mattered for a recommendation list when another factor, such as an earlier ranking, had already determined the order of equally rated titles.

## Performance Analysis

Bubble Sort had an O(n) best case because it stopped after a pass with no swaps. Its average and worst cases were O(n²), making it a poor choice for massive, randomly ordered lists. Merge Sort took O(n log n) time in the best, average, and worst cases. It used O(n) additional space for merging, while Bubble Sort's copy of the input also required O(n) space in this implementation.

Merge Sort scaled better for large trending lists because dividing the work into halves limited the number of comparison levels. Its halves also offered opportunities for parallel processing, although the program itself did not run in parallel. Bubble Sort remained straightforward to understand and could work reasonably for a small or nearly sorted playlist.

## Reflection for Initial Discussion Post

While completing this assignment, I learned how an early-exit check changed Bubble Sort's behavior on already sorted data and how Merge Sort used recursion to divide a problem into smaller parts. I also learned that stability depended on specific comparison choices: Bubble Sort could not swap equal values, and the merge step had to select the left item first when values were equal.

The main challenge was checking more than whether the final numbers appeared in order. Two equally rated streaming titles could be sorted by rating while still losing their original relative order. I addressed this by using content items with equal ratings and checking their title order after both sorts. I also tested empty, single-element, reverse-sorted, and duplicate-value lists.

Bubble Sort was simple and its early exit helped with nearly sorted lists, but its O(n²) average and worst-case time made it unsuitable for large datasets. Merge Sort required additional memory and more involved code, but its O(n log n) time made it the better choice for massive recommendation lists. I would use Bubble Sort for a small demonstration and Merge Sort when performance at scale mattered.
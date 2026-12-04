# Lecture 1 - written answers

## Numerical

**(a)** Insertion sort on [4, 3, 2, 1]:

- comparisons = 6
- shifts = 6

This is the worst case, the list is fully reversed, so every element gets compared and shifted all the way back to the start. It matches the formula n(n-1)/2 = 4*3/2 = 6.

**(b)** Insertion sort on the sorted list [1, 2, 3, 4]:

- comparisons = 3
- shifts = 0

This is the best case. Each element is compared once with the one before it and stays in place, so we get n-1 = 3 comparisons and nothing moves.

**(c)** Worst case with n = 1000 takes 2 ms. Insertion sort is O(n^2), so when n becomes 3 times bigger the time becomes about 3^2 = 9 times bigger. So for n = 3000 the time is roughly 9 * 2 = 18 ms.

## Essay Question

Insertion sort is efficient for small or nearly sorted inputs, but impractical for large random ones. Discuss.

Insertion sort runs in O(n) in the best case, when the list is already sorted, because every element is compared once and nothing shifts. In the worst case, a fully reversed list, it takes O(n^2), since element j needs j comparisons and j shifts. The average case on random data is also O(n^2), because on average each element moves about half way back.

The cost is really driven by the number of shifts, not just the comparisons. Each shift is a write to memory, and the total number of shifts equals the number of inversions in the list. A nearly sorted list has few inversions, so insertion sort finishes almost in linear time. A random list has about n^2/4 inversions on average, which is why it gets slow so fast as n grows.

For space, insertion sort sorts in place and only needs O(1) extra memory, unlike merge sort which needs O(n) extra space but guarantees O(n log n) time. So the trade-off is: insertion sort gives up worst-case speed to save memory and stay simple.

Because of this, insertion sort is the right choice when the input is small, when it is almost sorted, or when memory is tight. That is also why real sorting libraries use it as the final step inside faster algorithms for small chunks.

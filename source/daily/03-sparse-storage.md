# 3. Sparse storage (matrix with mostly missing entries)

![Sparse matrix diagram](visuals/sparse_matrix_csr.svg)

Interview question: "How do you store a multi-dimensional matrix efficiently when most entries are missing or null?"

## The one idea

Store only the entries that exist, plus enough index data to find them. The right layout depends on how the data is read, so ask before you answer.

## Ask first

1. How sparse is it? 50% empty and 99.9% empty need different answers.
2. How is it read? One cell at random, a whole row, or math such as a dot product?
3. Is it written after it is built, or built once and read many times?
4. Is "missing" the same as zero, or is null different from zero?

## The layouts

| Layout | What you store | Good at | Bad at |
|---|---|---|---|
| Hash map keyed by coordinates | `(i, j, k) -> value` | Random read and write, O(1) | Scanning a row in order. High memory per entry |
| Coordinate list (COO) | Sorted list of `(i, j, k, value)` | Simple. Works for any number of dimensions | Lookup needs binary search, O(log n) |
| Compressed sparse row (CSR) | `values`, `column_index`, and `row_start` with one entry per row | Row scans and matrix math. Smallest for 2D | Inserts are O(n), so build once |
| Bitmap plus packed values | 1 bit per cell saying "present", then only the present values | Moderately sparse data. Tells null from zero | Very sparse data, since you still pay 1 bit per cell |
| Chunked | Cut the matrix into blocks. Skip empty blocks | Clustered data such as images and time series | Evenly scattered entries |

## More than two dimensions

1. **Flatten the coordinates to one number.** For shape `(A, B, C)`, cell `(i, j, k)` becomes `i*B*C + j*C + k`. Any dimension count is now a sorted list or hash map of `(number, value)`.
2. **Nest the compression.** Compress dimension one, then for each kept index compress dimension two, and so on. Shared prefixes are stored once, like a trie. The name is compressed sparse fiber.

## Numbers (8-byte values, 4-byte indexes, 2D)

1. Dense: 8 bytes per cell, filled or not.
2. COO: 16 bytes per filled cell. Beats dense only when under half the cells are filled.
3. CSR: 12 bytes per filled cell plus 4 bytes per row.
4. Bitmap: 1 bit per cell plus 8 bytes per filled cell. Beats 2D COO once more than about 1 cell in 64 is filled.

If the data has long runs of the same value or of nulls, add run-length encoding: store `(value, count)` pairs.

## Exercise (12 minutes, plain editor, no AI)

1. A 1000 x 1000 x 1000 matrix of 8-byte values is 0.1% filled. Work out the memory for dense, for a flattened sorted list, and for bitmap plus packed values. Which wins?
2. Write a `SparseVector` class in Python with `__init__(nums)` and `dot(other)`. Target: under 8 minutes.
3. Out loud: one vector has 10 filled entries and the other has 10 million. What changes?

## Answers (cover these until you are done)

1. 1 billion cells, 1 million filled.
   - Dense: 8 GB.
   - Flattened sorted list: the index fits in 4 bytes (1 billion is under 4.29 billion), so 12 bytes x 1 million = 12 MB.
   - Bitmap: 1 billion bits = 125 MB, plus 8 MB of values = 133 MB.
   - The sorted list wins by about 11 times. The bitmap loses because it pays for every empty cell.
2. Two pointers over sorted `(index, value)` pairs, O(n + m):

```python
class SparseVector:
    def __init__(self, nums):
        self.pairs = [(i, v) for i, v in enumerate(nums) if v != 0]

    def dot(self, other):
        a, b = self.pairs, other.pairs
        i = j = total = 0
        while i < len(a) and j < len(b):
            if a[i][0] == b[j][0]:
                total += a[i][1] * b[j][1]
                i += 1
                j += 1
            elif a[i][0] < b[j][0]:
                i += 1
            else:
                j += 1
        return total
```

3. Loop over the 10 and binary search the 10 million: O(n log m), about 10 x 23 steps instead of 10 million. A hash map for the big vector gives O(n) but costs more memory.

## What a staff-level interviewer asks next

1. **"How do you read one cell from the bitmap layout?"** You need the count of set bits before that position to find the value. Store a running count every 512 bits, then count the rest with popcount.
2. **"Writes arrive all the time."** CSR cannot take inserts cheaply. Keep a small hash map for new writes and merge it into the compact form in batches. Same shape as an LSM tree.
3. **"Multiply two sparse matrices."** Loop over filled entries of A only. For each `A[i][k]`, loop over filled entries of row k of B. Never touch empty cells.
4. **"It does not fit on one machine."** Shard by row range or by chunk. Chunked layout makes this easy because each chunk is self-contained.

## One-breath answer

"I'd ask how sparse it is and how it's read. For random access, a hash map on a flattened index. For row scans or math, CSR, built once. If null differs from zero or it's only moderately sparse, a bitmap plus packed values. If the data is clustered, chunk it and skip empty chunks."

## Recall questions for the next day

1. Name four layouts and what each is good at.
2. How do you turn `(i, j, k)` into one number?
3. Two vectors of very different sizes: how do you do the dot product?

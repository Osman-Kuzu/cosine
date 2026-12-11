# cosine

Cosine similarity. Length cancels, so `[1, 0]` and `[2, 0]` score `1.0`.

```python
import cosine

cosine.cosine([1.0, 0.0], [2.0, 0.0])  # 1.0
cosine.cosine([1.0, 0.0], [0.0, 1.0])  # 0.0
```

`python cosine.py` prints:

```
1.0
0.0
```

The demo uses identical vectors for the first line. The test uses `[1, 0]` against `[2, 0]`, which is the case that shows length does not matter.

## What it does

`dot(a, b) / (|a| * |b|)`. The result is in `[-1, 1]`.

Different lengths, an empty pair, or a zero vector raise `ValueError`. A zero vector has no direction, so the function refuses it instead of returning `0`.

## Run the tests

```
python -m unittest test_cosine.py
```

## Limits

One pair of vectors. No cosine distance (`1 - similarity`) and no pairwise scores for a list of rows. Both are unchecked in `ROADMAP.md`. Standard library only.

MIT.
## Arguments

```
python cosine.py 1,0 0,1
```

```
0.0
```

Each argument is one vector. No arguments still prints both examples above.

`cosine_distance` is `1 - cosine`. Orthogonal vectors score `1.0`.

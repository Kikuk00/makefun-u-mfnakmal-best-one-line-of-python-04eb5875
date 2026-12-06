# Strategy — Best One Line of Python

## The entry

```python
print('\n'.join(''.join('#' if (i&j)==j else ' ' for j in range(i+1)) for i in range(32)))
```

90 characters, one line, no imports, Python 3 stdlib only (it uses nothing
beyond built-ins). Verified by running the line itself with `python3`: it
prints a 32-row Sierpiński triangle and exits cleanly.

## The trick

The whole idea is one test: `(i&j)==j`.

- `i&j` keeps only the bits set in *both* `i` and `j`.
- `(i&j)==j` is true exactly when every 1-bit of `j` is also a 1-bit of `i`
  — in other words, when `j` is a "submask" of `i`.
- By Lucas's theorem, that is exactly when the binomial coefficient
  C(i, j) is odd. So the nested comprehensions are printing Pascal's
  triangle modulo 2 — and Pascal's triangle mod 2 is the Sierpiński
  triangle. A fractal falls out of integer arithmetic; no recursion,
  no drawing library, no explicit geometry anywhere in the line.

The rest is plumbing a Python reader already knows: the inner
`''.join(...)` builds one row, the outer `'\n'.join(...)` stacks 32 of
them, and one `print` shows the result. The two `range` calls do the
sizing — `range(32)` is a power of two, so the triangle comes out
complete and self-similar at every scale (rows 0–7, 0–15, 0–31 are each
a perfect smaller copy). Change `32` to `16` or `64` and the fractal
still holds; change `'#'` to any character to restyle it.

## What it does when run

It prints 32 lines to stdout, for example the first eight rows:

```
#
##
# #
####
#   #
##  ##
# # # #
########
```

…and continues in the same self-similar pattern to row 31, ending in a
solid 32-character row. No input, no files, no side effects, instant.

## How it hits each judging criterion

1. **One line that does something surprising / clever / genuinely useful.**
   It *is* one line, and it draws a fractal — the surprise is that the
   fractal was never drawn, it was *computed*: a bitwise submask test
   turns out to be a picture. It also teaches a reusable fact: `(i&j)==j`
   is the standard idiom for "is `j` a submask of `i`", useful in
   bitmask DP, subset enumeration, and combinatorics code.
2. **Surprises on a first read.** Nothing in the line mentions triangles,
   fractals, Pascal, or drawing. A reader sees a `print` with two joins
   and a bitwise comparison and has to pause — then the output resolves
   the puzzle. The trick is a real idea (Lucas's theorem), not a stunt:
   the same test is how you would genuinely test binomial parity.
3. **Useful / clever beyond the novelty.** Beyond the picture, the line
   is a working demonstration of three transferable tools: the submask
   test `(i&j)==j`, nested generator joins as a compact way to build
   text grids, and the fact that Pascal mod 2 generates the Sierpiński
   triangle / Rule 90 cellular automaton. A reader can lift any of the
   three into real code.
4. **Runs as written.** Valid syntax (checked with `compile`), no
   imports, no Python-version tricks, deterministic output. Tested by
   running the exact line from `entry.txt` with `python3` and by running
   `main.py` twice into two different output directories — byte-identical
   `entry.txt` both times, 90 characters, valid UTF-8, single line.
5. **Tight.** 90 of the 500 allowed characters. Every token earns its
   place: `print` + two `join`s for output, one conditional expression
   for the test, two `range`s for the grid, `'#'`/`' '` for the two
   states. Nothing decorative, and it stays legible — a Python reader
   can follow each piece without decoding golf tricks.

## Why not the obvious clichés

No primes sieve, no FizzBuzz, no one-line quicksort. Those are puzzles
with known answers. This line's answer is a picture the reader did not
expect from arithmetic, and the mechanism behind it (Lucas's theorem)
is something most Python programmers have never met — so it lands as a
discovery, not a recitation.

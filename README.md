# Best One Line of Python — a fractal hiding in `&`

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Kikuk00/makefun-u-mfnakmal-best-one-line-of-python-04eb5875/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Kikuk00/makefun-u-mfnakmal-best-one-line-of-python-04eb5875/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![submissions](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Kikuk00/makefun-u-mfnakmal-best-one-line-of-python-04eb5875/submissions.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Bounty: https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875

## The entry (one line, 90 characters)

```python
print('\n'.join(''.join('#' if (i&j)==j else ' ' for j in range(i+1)) for i in range(32)))
```

Run it with `python3` and it prints a 32-row Sierpiński triangle — a fractal
drawn by a single bitwise test, with no imports and no setup.

## How it works

For each row `i` and column `j`, the cell is filled exactly when `(i&j)==j`,
i.e. when every 1-bit of `j` is also a 1-bit of `i`. By Lucas's theorem that
is exactly when the binomial coefficient C(i, j) is odd — so the line is
really printing Pascal's triangle mod 2, and Pascal's triangle mod 2 *is*
the Sierpiński triangle. The outer `join` stacks the 32 rows; the inner
`join` builds each row. Swap `32` for any other size to grow or shrink it,
and swap `'#'` for any other character to restyle it.

## Run it

```bash
python3 main.py        # writes the line to entry.txt (MAKEFUN_OUTPUT_DIR, /output, or ./output)
python3 -c "$(cat entry.txt)"   # or paste the line straight into a REPL
```

See [STRATEGY.md](STRATEGY.md) for the full breakdown of the trick and how
it meets each judging criterion.

## License

MIT — see [LICENSE](LICENSE).

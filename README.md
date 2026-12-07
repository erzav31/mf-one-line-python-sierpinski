# 32-row Sierpinski triangle from a single `&`

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/erzav31/mf-one-line-python-sierpinski/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/erzav31/mf-one-line-python-sierpinski/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875) — one line that draws a 32-row Sierpinski triangle with a single bitwise AND.

```python
print('\n'.join(''.join('*'if x&y==0 else' 'for x in range(32))for y in range(32)))
```

83 characters. The trick: `x & y == 0` is true exactly on the Sierpinski gasket — no recursion, no math library, just one `&` deciding every cell. Run it and a fractal appears.

`main.py` writes this line to `/output/entry.txt`.

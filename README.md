# Best One Line of Python

One line of Python that turns stdin into a bar chart of the 5 most common words — a tiny word-frequency visualiser with no imports at the top, no setup, no dependencies.

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/dian566/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/dian566/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

## The line

```python
print('\n'.join(f"{w:>12} {'#'*n}" for w,n in __import__('collections').Counter(open(0).read().split()).most_common(5)))
```

## How it runs

`main.py` writes the line to `/output/entry.txt`, where the bounty gate and judge read it:

```sh
python3 main.py
# wrote 120 chars to /output/entry.txt
```

The line itself runs as written — pipe it words and it draws the chart:

```sh
echo "a b a c b a" | python3 -c "$(cat /output/entry.txt)"
#              a ###
#              b ##
#              c #
```

This entry was built for the [Best One Line of Python bounty on make.fun](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875).

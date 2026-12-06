# Best One Line of Python — entry for make.fun bounty
# u-mfnakmal-best-one-line-of-python-04eb5875 ($2, one paid place).
#
# One line, run as written: reads words from stdin and prints the
# 3 most common ones with their counts. Try it:
#   echo "a b a c b a" | python3 main.py
#   -> [('a', 3), ('b', 2), ('c', 1)]
print(__import__('collections').Counter(open(0).read().split()).most_common(3))

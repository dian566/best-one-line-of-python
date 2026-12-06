# Best One Line of Python — entry for make.fun bounty
# u-mfnakmal-best-one-line-of-python-04eb5875 ($2, one paid place).
#
# The program writes the entry — one line of Python — to /output/entry.txt,
# where the gate and the judge read it. The line itself reads words from
# stdin and prints the 5 most common as a bar chart. Run as written:
#   echo "a b a c b a" | python3 -c "<the line>"
#              a ###
#              b ##
#              c #
import os

LINE = "print('\\n'.join(f\"{w:>12} {'#'*n}\" for w,n in __import__('collections').Counter(open(0).read().split()).most_common(5)))"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(f"wrote {len(LINE)} chars to /output/entry.txt")

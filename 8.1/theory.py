from itertools import *

alph = sorted("ФОКУС")
for val in product(alph, repeat=5):
    val = "".join(val)
    # print(val)

alph = sorted("ФОКУС")
for pos, val in enumerate(product(alph, repeat=5), start = 1):
    val = "".join(val)
    # print(pos, val)

k = 0
alph = sorted("ФОКУС")
for val in product(alph, repeat=5):
    val = "".join(val)
    k+=1
    print(k, val)
ans = []
from math import*
for N in range(1, 10000):
    L = 248
    i = ceil(log2(N))
    n = 75600
    V = 16 * 2**20
    I = ceil(L * i / 8)
    if I * n >= V:
        ans.append(N)
print(min(ans))
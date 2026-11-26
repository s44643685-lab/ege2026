from math import*
for L in range(1, 10000):
    N = 52 + 10 + 458
    i = ceil(log2(N))
    n = 862
    V = 276 * 1024
    I = ceil(L * i / 8)
    if I * n <= V:
        print(L)
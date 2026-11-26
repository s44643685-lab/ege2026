from math import*
for L in range(1, 10000):
    N = 450 + 26 + 10
    i = ceil(log2(N))
    n = 708
    V = 213 * 1024
    I = ceil(L * i / 8)
    if I * n > V:
        print(L)
        break
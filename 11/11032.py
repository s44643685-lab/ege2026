from math import*
for L in range(1,10000):
    N = 963 + 10 + 52
    i = ceil(log2(N))
    n = 2000
    V = 693 * 1024
    I = ceil(L * i / 8)
    if I * n <= V:
        print(L)
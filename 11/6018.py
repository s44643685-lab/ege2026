from math import*
L = 35
N = 10 + 2050
n = 32768
i = ceil(log2(N))
I = ceil(L * i / 8)
V = n * I / 1024
print(V)
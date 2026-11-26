from math import*
L = 252
N = 1700 + 10
i = ceil(log2(N))
n = 4096
I = ceil(L * i / 8)
V = I * n / 1024
print(V)
ans = []
for N in range(1, 10000):
    R = bin(N)[2:]
    t = R[1::2].count("1")
    h = R[0::2].count("0")
    R = abs(t - h)
    if R == 5:
        ans.append(N)
print(min(ans))
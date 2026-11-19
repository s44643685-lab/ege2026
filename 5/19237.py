ans = []
for N in range(1, 10000):
    R = int(input("N: "))[2:]
    result = ""
    while R > 0:
        result = str(R % 3) + result
        R //= 3
    if N % 3 == 0:
        R = R + R[-3:]
    else:
        R = R.replace("1","2")
        R = int(R, 3)
        if R > 220:
            ans.append(N)
print(min(ans))


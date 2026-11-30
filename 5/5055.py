ans = []
for N in range(1, 10000):
    R = bin(N)[2:]
    if R.count("1") % 2 == 0:
        R = "0" + R[2:] + "10"
    else:
        R = "1" + R[2:] + "11"
    R = int(R, 2)
    if R > 16:
         ans.append(N)
print(min(ans))
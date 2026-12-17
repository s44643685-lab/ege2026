from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]

ans = []
for N in range(1, 10000):
    R = convert(N, 3)
    if N % 3 == 0:
        R = R + R[-2:]
    else:
        n = convert(((R.count("1") + R.count("2") * 2) * 3), 3)
        R = R + n
    R = int(R, 3)
    if R % 2 != 0 and R > 208:
        ans.append(R)
print(min(ans))



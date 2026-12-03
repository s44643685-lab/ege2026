from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num%sys]
        num //= sys
    return res[::-1]
ans = []
for N in range(1, 10000):
    R = convert(N, 3)
    n = R.count("1") + R.count("2") * 2 + R.count("3") * 3
    if n % 3 == 0:
        R = R + "212"
    else:
        R = R + convert(n * 2, 3)
    R = int(R , 3)
    if R > 490:
        ans.append(R)
print(min(ans))

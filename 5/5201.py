from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
ans = []
for N in range(1, 10000):
    R = convert(N, 4)
    n = R.count("1") + R.count("2") * 2 + R.count("3") * 3
    if n % 2 == 0:
        R = R + R[-2:]
    else:
        R = "2" + R + "0"
    R = int(R, 4)
    if R > 120 and R % 2 == 0:
        ans.append(R)
print(min(ans))
from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num%sys]
        num //= sys
    return res[::-1]
ans = []
for i in range(1, 10000):
    num5 = convert(i, 5)
    num3 = convert(i, 3)
    num16 = convert(i, 16)
    if len(num5) == 4 and len(num3) == 5 and num16[-1] == "d":
        ans.append(i)
print(len(ans))

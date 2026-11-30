from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
# m = 0
# for i in "1234598765":
#     m += int(i)
# print(m)
# m = sum(map(int, "13579086"))
# print(m)



ans = []
for N in range(1, 10000):
    R = convert(N, 3)
    if N % 2 == 0:
        R = R + R[-2:]
    else:
        v = sum(map(int, R))
        R = R + convert(v, 3)
    R = int(R, 3)
    if N > 9:
        ans.append([R, N])
print(min(ans))



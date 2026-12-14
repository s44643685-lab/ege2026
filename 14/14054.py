num = 2 * 2187**567 + 729**566 - 2 * 243**565 + 81**564 - 2 * 27**563 - 6561
from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
num = convert(num, 27)
print(num)


p = 0
for i in num:
    i = int(i, 27)
    if i > 9:
        p += 1
print(p)
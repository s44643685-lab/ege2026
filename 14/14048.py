num = 2 * 2187**2020 + 729**2021 - 2 * 243**2022 + 81*2023 - 2 * 27**2024 - 6561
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


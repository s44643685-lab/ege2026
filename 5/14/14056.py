num = 5 * 1296**2021 - 4 * 216 **2022 + 3 * 36**2023 - 2 * 6**2024 - 2025
from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
num = convert(num, 36)
if num % 2 == 0:

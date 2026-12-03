num = 11 * 15**65 + 18 * 15**38 - 14 * 15**17
from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res [::-1]
num = convert(num, 15)
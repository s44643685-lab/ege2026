num = 4 * 625**9 - 25**15 + 2 * 5**11 - 7
from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
num = convert(num, 5)
print(num.count("4"))
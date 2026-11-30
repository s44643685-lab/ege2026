num = 7 * 729**543-81**765-5*9**987-20
from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
num = convert(num, 9)
print(num.count("8"))
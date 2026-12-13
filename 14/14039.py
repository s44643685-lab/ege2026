from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
for x in range(1, 2031):
    num = 3**100 - x
    num = convert(num, 3)
    if num.count("0") == 1:
        print(x)

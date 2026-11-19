# позволяет перевести из десятичной системы счисления, в любую другую до 36-ричной

from string import printable

def convert(num, sys):
    res = ""
    while  num != 0:
        res += printable[num % sys]
        num = num // sys
    return res[::-1]

a = convert(471,20)
print(a)

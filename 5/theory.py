# позволяет перевести из десятичной системы счисления, в любую другую до 36-ричной

from string import printable

def convert(num, sys):
    res = ""
    while  num != 0:
        res += printable[num % sys]
        num = num // sys
    return res[::-1]

a = convert(471,20)
# print(a)

r = "6593"
s = 0
for i in r:
    s += int(i)
print(s)

s1 = sum(map(int, r))
print(s1)
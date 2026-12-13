from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]

for x in range(1, 3001):
    num = 9**150 + 9**30 - x
    num = convert(num, 9)
    if num.count("0") == 122:
        print(x)
        break 

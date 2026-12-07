from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
for x in printable[:67]:
    num1 = int(f"73{x}1{y}", 67)
    for x in printable[:x]:
       num2 = int(f"49{y}6", x)
    num = num1 + num2
    if num % 14 == 0:
        print(x, num // 14)
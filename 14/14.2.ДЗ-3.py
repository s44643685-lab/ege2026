from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
for x in printable[:13]:
    num1 = int(f"9{x}AB", 13)
    for x in printable[:16]:
       num2 = int(f"{x}46C", 16)
       for x in printable[:15]:
           num3 = int(f"B7{x}", 15)
    num = num1 + num2 - num3
    if num % 14 == 0:
        print(x, num // 14)
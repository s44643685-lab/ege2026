from string import printable
def convert(num, sys):
    res = ""
    while num:
        res += printable[num % sys]
        num //= sys
    return res[::-1]
for N in range(2, 36):
    num1 = convert(41, N)
    num2 = convert(131, N)
    if num1[-1] == "2" and num2[-1] == "1":
        print(N)

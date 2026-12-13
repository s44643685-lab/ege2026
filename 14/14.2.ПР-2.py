from string import printable
ans = []
for x in range(10, 14):
    for y in range(9, x):
        num1 = int(f"7{printable[x]}37{printable[y]}", 14)
        num2 = int(f"9{printable[y]}63", x)
        num3 = int(f"15148", y)
        num = num1 + num2 - num3
        if num == 298279:
            print(num//(x + y))
#     ans.append(num)
# print(max(ans))

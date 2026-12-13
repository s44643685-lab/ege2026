num = 39 * 121**319 + 46 * 11**913 - 15 * 1331**15 - 1993
p = 0
while num:
    if num % 121 >= 64 and num % 121 <= 104:
        p += 1
    num //= 121
print(p)


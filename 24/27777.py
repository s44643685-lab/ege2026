from string import digits, ascii_uppercase
data = "TW628HSN2IOO2OJWBGY27019929UUWHEBBHSJIIUUEABS8987T26U6536TG6755TR"
ascii = digits + ascii_uppercase
good = ascii[:12]
bad = ascii[12:]
for i in good:
    data = data.replace(i, "*")
for i in bad:
    data = data.replace(i, "-")
data = data.split("-")
print(data)
m = max(data, key=len)
print(len(m))
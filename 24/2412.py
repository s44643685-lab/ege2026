from string import digits, ascii_uppercase
with open ("2412.txt") as f:
    data = f.readline()
ascii = digits + ascii_uppercase
good = ascii[:16]
bad = ascii[16:]
for i in good:
    data = data.replace(i, "*")
for i in bad:
    data = data.replace(i, "-")
data = data.split("-")
print(data)
n = max(data, key=len)
print(len(n))
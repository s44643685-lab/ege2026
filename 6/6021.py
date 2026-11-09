from turtle import *
screensize(5000, 5000)
tracer(False)

m = 5
left(90)

for i in range(3):
    fd(7 * m)
    rt(90)
    fd(12 * m)
    rt(90)

up()

fd(4 * m)
rt(90)
fd(6 * m)
lt(90)

down()

for i in range(4):
    fd(83 * m)
    rt(90)
    fd(77 * m)
    rt(90)

up()

for x in range(0, 7):
    for y in range(0, 4):
        dot(3, "red")
        goto(x * m, y * m)

print((13-0)*(8-0))
update()
done()
print(7*4)
print((7+71)*(4+80))
print(6552+104-28)
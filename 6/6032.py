from turtle import *
screensize(5000, 5000)
tracer(False)

m = 15

for i in range(2):
    fd(3 * m)
    rt(90)
    fd(20 * m)
    rt(90)

up()

bk(8 * m)
rt(90)
fd(9 * m)
lt(90)

down()

for i in range(2):
    fd(16 * m)
    rt(90)
    fd(8 * m)
    rt(90)

up()

for x in range(0, 4):
    for y in range(-17, -8):
        goto(x * m, y * m)
        dot(3, "red")
print(153 + 84 - 36)

update()
done()


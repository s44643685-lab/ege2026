from turtle import *
screensize(5000, 5000)
tracer(False)

m = 20

for i in range(2):
    fd(7 * m)
    rt(90)
    fd(18 * m)
    rt(90)

up()

bk(-2 * m)
rt(90)
fd(9 * m)
lt(90)

down()

for i in range(2):
    fd(8 * m)
    rt(90)
    fd(5 * m)
    rt(90)

up()

for x in range(2, 8):
    for y in range(-14, -8):
        dot(3, "red")
        goto(x * m, y * m)

update()
done()
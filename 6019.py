from turtle import *
screensize(2000,2000)
tracer(False)

m = 15
left(90)

for i in range(2):
    fd(21 * m)
    rt(90)
    fd(27 * m)
    rt(90)

up()

fd(9 * m)
rt(90)
fd(10 * m)
lt(10)

down()

for i in range(2):
    fd(86 * m)
    rt(90)
    fd(47 * m)
    rt(90)

up()

for x in range(0, 100):
    for y in range(-30, 35):
        goto(x * m, y * m)
        dot(2, "red")

update()
done()
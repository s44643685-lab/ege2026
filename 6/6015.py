from turtle import *
screensize(2000,2000)
tracer(False)

m = 15

for i in range(2):
    fd(8 * m)
    rt(90)
    fd(18 * m)
    rt(90)

up()

fd(4 * m)
rt(90)
fd(10 * m)
lt(90)

down()

for i in range(2):
    fd(17 * m)
    rt(90)
    fd(7 * m)
    rt(90)

up()

for x in range(4, 9):
    for y in range(-17, -9):
        goto(x * m, y * m)
        dot(3, "red")
print(315-40)
update()
done()

from turtle import *
screensize(5000, 5000)
tracer(False)

left(90)

m = 15

for i in range(2):
    fd(28 * m)
    rt(90)
    fd(18 * m)
    rt(90)

up()

fd(14 * m)
rt(90)
fd(10 * m)
lt(90)

down()

for i in range(2):
    fd(30 * m)
    rt(90)
    fd(7 * m)
    rt(90)

up()

for x in range(10, 18):
    for y in range(29, 45):
        goto(x * m, y * m)
        dot(3, "red")
print((19 * 29)+((18-10)*(45-29)))
update()
done()
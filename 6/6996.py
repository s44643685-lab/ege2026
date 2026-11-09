from turtle import *
screensize(2000,2000)
tracer(False)

m = 15

for i in range(2):
    fd(24 * m)
    rt(90)
    fd(16 * m)
    rt(90)

up()

fd(10 * m)
rt(90)
fd(8 * m)
lt(90)

down()

for i in range(2):
    fd(15 * m)
    rt(90)
    fd(28 * m)
    rt(90)

up()

for x in range(11, 24):
    for y in range(-15, -8):
        goto(x * m, y * m)
        dot(3, "red")
print((24 - 11) * (-8 - -15))
update()
done()
from turtle import *
screensize(2000,2000)
tracer(False)

m = 20

for i in range(2):
    fd(10 * m)
    rt(90)
    fd(20 * m)
    rt(90)

up()

fd(3 * m)
rt(90)
fd(7 * m)
lt(90)

down()

for i in range(2):
    fd(70 * m)
    rt(90)
    fd(90 * m)
    rt(90)

up()

for x in range(0, 11):
    for y in range(-20, 1):
        goto(x * m, y * m)
        dot(3, "red")

print(8*14)

update()
done()

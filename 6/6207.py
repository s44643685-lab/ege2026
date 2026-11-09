from turtle import *
screensize(5000, 5000)
tracer(False)

m = 10
left(90)

for i in range(2):
    fd(25 * m)
    rt(90)
    fd(10 * m)
    rt(90)

fd(3 * m)
lt(90)
fd(15 * m)
rt(90)

for i in range(2):
    fd(9 * m)
    rt(90)
    fd(32 * m)
    rt(90)

up()

for x in range(-15, 1):
    for y in range(3, 13):
        dot(3, "red")
        goto(x * m, y * m)
print((13-3-1)*(1+15-1))
update()
done()

import turtle

t = turtle.Turtle()
t.speed(0)
t.hideturtle()
turtle.bgcolor("red")

# Büyük beyaz daire (ay)
t.up()
t.goto(-20, -100)
t.setheading(0)
t.color("white")
t.down()
t.begin_fill()
t.circle(100)
t.end_fill()

# İç kırmızı daire (oyma efekti)
t.up()
t.goto(10, -80)
t.color("red")
t.down()
t.begin_fill()
t.circle(80)
t.end_fill()

# Yıldız çizimi fonksiyonu
def star(x, y, size):
    t.up()
    t.goto(x, y)
    t.setheading(0)
    t.color("white")
    t.down()
    t.begin_fill()
    for _ in range(5):
        t.forward(size)
        t.right(144)
    t.end_fill()

# Yıldız
star(120, 10, 60)

turtle.done()

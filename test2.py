'''import calendar
print(calendar.month(2025,5))'''


from turtle import *
import random; speed(0);
bgcolor("black")

pensize(3); up(); goto(0,120); down();color("green")
for i in range(50): circle(180);left(7)
def tri(a): seth(a); begin_fill();fd(120);rt(120);fd(120);end_fill()
color("red");up();goto(0,140);down();begin_fill();circle(30);end_fill()
for a in (160,20): tri(a)

spots=[(140,40),(-140,60),(120,-60),(-60,-120),(100,110),(-100.110)]
for x,y in spots:
    up();goto(x,y);done();color(random.choice(["yellow","red"]))
    begin_fill();circle(15);end_fill()

up();goto(-160,140);color("white")
write("MERRY CHRISTMAS",font=("Seriff sans",22,"bold"))
hideturtle(); done()
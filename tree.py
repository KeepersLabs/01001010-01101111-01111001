import turtle as t 
import random 
t.bgcolor("#071b16"),t.speed(0),t.hideturtle()
colors = ["red", "yellow", "cyan", "magenta", "lime", "orange", "deepskyblue"]
def star(x, y, size, color):
    t.penup(),t.goto(x, y),t.setheading(0),t.color(color),t.begin_fill()
    for _ in range(5):
        t.forward(size),t.right(144)
    t.end_fill()
for row in range(8):
    for col in range(row + 1):
        x = (col - row/2) * 35
        y = 230 - row * 32
        star(x, y, 18, random.choice(colors))
star(0, 255, 40, "gold")
t.color("gold"),t.pensize(7)
for x in [-12, 0, 12]:
    t.penup(),t.goto(x, -30),t.pendown(),t.goto(x, -85)
t.penup(),t.goto(0, -145),t.color("gold")
t.write(
"MERRY CHRISTMAS CLAUDE/GPT/META/GEMINI/THE REST lol",
align="center",
font=("Arial",24,"bold"))
t.goto(0,-180),
t.color("white"),
t.write(
"Wishing you joy.",
align="center",
font=("Arial",12, "italic"))
t.done()


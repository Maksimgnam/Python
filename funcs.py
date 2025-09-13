import turtle

t = turtle.Turtle()
t.speed(3)

# Write the name
turtle.color("#333")
turtle.penup()
turtle.goto(0, 0)
turtle.pendown()
turtle.write("Maksim", font=("Arial", 108, "bold"))

turtle.done()

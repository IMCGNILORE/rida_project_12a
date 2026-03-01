import turtle

# create the turtle (pen)
pen = turtle.Turtle()
pen.speed(10)  # make it draw fast

# set the background color
turtle.bgcolor("lightblue")

# colors to use
colors = ["red", "orange", "yellow", "green", "blue", "purple"]

# draw a colorful flower
for i in range(36):
    pen.color(colors[i % 6])  # choose a color
    pen.circle(100)            # draw a circle
    pen.right(10)              # turn a little

# write a message
pen.penup()
pen.goto(-50, -200)
pen.pendown()
pen.color("black")
pen.write("Made by Me!", font=("Arial", 20, "bold"))

# keep the window open
turtle.done()

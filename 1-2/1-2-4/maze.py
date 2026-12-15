import turtle as trtl

wall_maker = trtl.Turtle()
wall_maker.left(90)
wall_maker.pensize(6)

# Defaults
num_walls = 30
wall_length = 25
increment = 25

for steps in range(num_walls):
    # Increment wall-length
    wall_length += increment


    wall_maker.forward(wall_length)

    # Draw Door
    wall_maker.penup()
    wall_maker.forward(increment * 2)
    wall_maker.pendown()
    # Draw the rest of the door
    wall_maker.forward(wall_length - 10 - (increment*2))
else:
    wall_maker.forward(wall_length)

# Turn wall_maker left for next wall
 wall_maker.left(90)

wall_maker.hideturtle()

wn = trtl.Screen()
wn.mainloop()
import turtle as trtl
import random as rand

drawer = trtl.Turtle()

#-----setup-----
apple_image = "apple.gif" # Store the file name of your shape

wn = trtl.Screen()
wn.setup(width=1.0, height=1.0)
wn.addshape(apple_image) # Make the screen aware of the new file
wn.bgpic("background.gif")

ground_height = -150
apple = trtl.Turtle()


letter_list = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M","N", "O",
               "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]


current_letter = "S"

#-----functions-----
#TODO Create a function that takes a turtle as its parameter and gives that turtle (apple)
# a new location on the tree, only if the list of letters is not empty. Associate the
# turtle with a new letter selected at random from the list of letters
def reset_apple(active_apple):
    # Global variables
    global current_letter, letter_list
    # Check if there are letters in the list
    if(len(letter_list) != 0):
        # Move to a new random location
        active_apple.goto(rand.randint(-400, 400), rand.randint(200, 400))
        # Change the letter
        draw_apple(active_apple, current_letter)


# given a turtle, set that turtle to be shaped by the image file
def draw_apple(active_apple, current_letter):
  active_apple.shape(apple_image)
  active_apple.showturtle()
  draw_letter(current_letter)
  wn.update()

def drop_apple():
    # Watch the apple drop
    wn.tracer(True)
    # Drop to the ground
    apple.goto(apple.xcor(), ground_height)
    # Clear the letter
    drawer.clear()
    # Hide the turtle
    apple.hideturtle()
    # Don't show the apple reset
    wn.tracer(False)
    # Reset the apple
    reset_apple(apple)

def draw_letter(current_letter):
    drawer.color("white")
    drawer.write(current_letter, font=("Arial", 74, "bold"))


#-----function calls-----
draw_apple(apple,current_letter)

wn.onkeypress(drop_apple, "a")

wn.listen()

wn.mainloop()
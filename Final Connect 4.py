import turtle


screen = turtle.Screen()
screen.title("Connect Four - Beginner")
screen.bgcolor("white")
screen.setup(700, 600)
screen.tracer(0)


# 7 columns, 6 rows
board = [
    [0,0,0,0,0,0],
    [0,0,0,0,0,0],
    [0,0,0,0,0,0],
    [0,0,0,0,0,0],
    [0,0,0,0,0,0],
    [0,0,0,0,0,0],
    [0,0,0,0,0,0]
]


current_player = 1
colors = {0: "white", 1: "red", 2: "yellow"}


drawer = turtle.Turtle()
drawer.speed(0)
drawer.penup()
drawer.hideturtle()




# title
text = turtle.Turtle()
text.hideturtle()
text.penup()
text.goto(-110,210)
text.pendown()
text.write("Connect 4",font=("Arial", 35, "bold"))








def draw_board():
    drawer.clear()


    # blue background
    drawer.goto(-220, -200)
    drawer.pendown()
    drawer.fillcolor("blue")
    drawer.begin_fill()


    drawer.forward(440)
    drawer.left(90)
    drawer.forward(380)
    drawer.left(90)
    drawer.forward(440)
    drawer.left(90)
    drawer.forward(380)
    drawer.left(90)


    drawer.end_fill()
    drawer.penup()


    # draw circles
    for c in range(7):
        for r in range(6):
            x = -210 + (c + 0.5) * 60 # makes circles centered and not on edge. 60 is space between circles
            y = -180 + (r + 0.5) * 60


            drawer.goto(x, y - 20)
            drawer.pendown()
            drawer.fillcolor(colors[board[c][r]]) # decide circle color before filling
            drawer.begin_fill()
            drawer.circle(20)
            drawer.end_fill()
            drawer.penup()


    screen.update()




def get_col(x):
    col = int((x + 210) // 60) # 60 is the distance between the circles. This centralizes the circles
    if 0 <= col <= 6:
        return col
    return -1 # basically this makes it so that if its full it doesnt do anything.




def drop_piece(col): # fucntion
    global current_player


    target_row = -1
    for r in range(6): # it basically finds the piece it can go to. -1 is like the start.
        if board[col][r] == 0:
            target_row = r
            break


    if target_row == -1:
        return


    board[col][target_row] = current_player # makes it alternate turns every click.


    if current_player == 1: # this part makes it alternate every time a click happens
        current_player = 2
    else:
        current_player = 1


    draw_board() # re draws the entire board with the new updated image every time drop piece fucntion is called




def handle_click(x, y): # find where the mouse is clicked
    col = get_col(x)
    if col == -1:
        return
    drop_piece(col) # makes color appear in the collum




screen.onclick(handle_click)


draw_board()
turtle.done()







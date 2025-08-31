import tkinter
import random


#window measurements
ROWS = 50
COL = 25
TILE_SIZE = 25
PADDLE_WIDTH = TILE_SIZE
PADDLE_HEIGHT= TILE_SIZE * 5

#game pieces
class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y

class Ball:
    def __init__(self, x, y):
        self.x = x
        self.y = y
#window
WINDOW_WIDTH = TILE_SIZE * ROWS
WINDOW_HEIGHT = TILE_SIZE * COL

window = tkinter.Tk()
window.title("Pong")
window.resizable(False, False) #User is not allowed to change window size

canvas = tkinter.Canvas(window, bg="black", width=WINDOW_WIDTH, height=WINDOW_HEIGHT, borderwidth= 0,highlightthickness=0)
canvas.pack()
window.update()

#center window
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (screen_width/2))
#width*height+x+y
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

#initialize game
ball = Ball(25*TILE_SIZE,(25/2)*TILE_SIZE)

tile1 = Tile(5*TILE_SIZE, (25/2)*TILE_SIZE)
tile2 = Tile(45*TILE_SIZE, (25/2)*TILE_SIZE)

velocityx = 0
velocityy = 0
ball_dx = random.choice([-1, 1]) * 5
ball_dy = random.choice([-1, 1]) * 5

def change_height(e):
    #print(e.keysym)
    global velocityx, velocityy
    #up and down movement
    if (e.keysym == "Up"):
        velocityx = 0
        velocityy = -1
    elif(e.keysym == "Down"):
        velocityx = 0
        velocityy = +1

def move():
    global tile1, tile2, ball

    tile1.y += velocityy * TILE_SIZE
    if tile1.y < 0:
        tile1.y = 0
    elif tile1.y + PADDLE_HEIGHT > WINDOW_HEIGHT:
        tile1.y = WINDOW_HEIGHT - PADDLE_HEIGHT

    tile2.y += velocityy * TILE_SIZE
    if tile2.y < 0:
        tile2.y = 0
    elif tile2.y + PADDLE_HEIGHT > WINDOW_HEIGHT:
        tile2.y = WINDOW_HEIGHT - PADDLE_HEIGHT

def move_ball():
    global ball, ball_dx, ball_dy
    ball.x += ball_dx
    ball.y += ball_dy
    #Collision with window
    if ball.y <= 0 or ball.y + TILE_SIZE >= WINDOW_HEIGHT:
        ball_dy *= -1
    if ball.x <= 0 or ball.x + TILE_SIZE >= WINDOW_WIDTH:
        ball_dx *= -1

    #collision with pannels
    if (ball.x <= tile1.x + PADDLE_WIDTH and ball.y + TILE_SIZE >= tile1.y and ball.y <= tile1.y + PADDLE_HEIGHT):
        ball_dx *= -1


    elif (ball.x + TILE_SIZE >= tile2.x and ball.y + TILE_SIZE >= tile2.y and ball.y <= tile2.y + PADDLE_HEIGHT):
        ball_dx *= -1


def draw():
    global ball, tile1, tile2
    move()
    move_ball()
    canvas.delete("all")
    canvas.create_rectangle(tile1.x, tile1.y, tile1.x + PADDLE_WIDTH, tile1.y + PADDLE_HEIGHT, fill="white")
    canvas.create_rectangle(tile2.x, tile2.y, tile2.x + PADDLE_WIDTH, tile2.y + PADDLE_HEIGHT, fill="white")
    canvas.create_rectangle(ball.x, ball.y, ball.x + TILE_SIZE, ball.y + TILE_SIZE, fill = "red")
    window.after(100, draw) #100ms draw will be called





draw()

window.bind("<KeyRelease>", change_height)
window.mainloop()



import tkinter as tk # game setup of modules
import random
from pygame import Rect
from PIL import Image, ImageTk

screen = tk.Tk()
screen.geometry('500x500')
screen.config(bg="#068591")

def setup(): # resets certain parts of the game for replay
    global birdy, velocity, obstacles, bird_score, score
    score = 0
    bird_score.config(text=f'Score: {score}')
    lost.forget()
    again.forget()
    birdy = 250
    velocity = 0
    for o in obstacles:
        canvas.delete(o)
    obstacles = [canvas.create_image(400, random.randint(200, 300), image=pipe_img)]
    bird_score.pack()
    canvas.pack()
    clock()

def lose():
    global lost, again, bird_score, high_score
    high_score = max(high_score, score)
    bird_score.pack_forget()
    canvas.place(x=-1000, y=-1000)
    lost = tk.Label(screen, text=f'\nYou lost lol! \n\nScore: {score} \nHigh Score: {high_score} \n', font=('Courier', 15, 'bold'), fg='red', bg='#068591')
    lost.pack()
    again = tk.Button(screen, text='Care to play again?', font=('Helvetica', 15), fg='#02262A', bg='#068591', command=setup)
    again.pack()

def jump(event):
    global velocity
    velocity = -10
    
def clock():
    global velocity, acceleration, birdx, birdy, bird_rect, rect1, rect2, floor, x, y, score
    canvas.tag_lower(background)
    if birdy > 440:
        lose()
        return
    velocity += acceleration
    birdy += velocity
    for o in obstacles:
        (x, y) = canvas.coords(o)
        canvas.coords(o, x-pipex_change, y)
        if x == 0:
            obstacles.remove(o)
            canvas.delete(o)
        elif obstacles.index(o) == len(obstacles)-1 and x == 300:
            obstacles.append(canvas.create_image(525, random.randint(200, 300), image=pipe_img))
            score += 1
            bird_score.config(text=f'Score: {score}')
            bird_score.pack()
    canvas.coords(bird, birdx, birdy)
    canvas.tag_raise(floor)
    bird_rect = Rect(220, birdy-30, 60, 30)
    for o in obstacles:
        (x, y) = canvas.coords(o) 
        rect1 = Rect(x-25, 0, 50, y-90)
        rect2 = Rect(x-25, y+90, 50, 410-y)
        if bird_rect.colliderect(rect1) or bird_rect.colliderect(rect2):
            lose() 
            return
    screen.after(10, clock) 

def go():
    global score, high_score, bird_score, canvas, pipe, pipe_img, pipex_change, \
        obstacles, img, bird_img, bird, birdx, birdy, img2, background_img, \
            background, floor, acceleration, velocity, lost, again
    score = 0
    high_score = 0
    bird_score = tk.Label(screen, text=f'Score: {score}', font=('Courier', 15), \
                          fg = "#02262A", bg='#068591')
    bird_score.pack()
    canvas = tk.Canvas(screen, width=500, height=500, bg='light blue')
    canvas.pack() # create pipes, bird, and floor
    pipe = Image.open('pipe.png')
    pipe = pipe.resize((250, 670))
    pipe_img = ImageTk.PhotoImage(pipe)
    pipex_change = 5
    obstacles = [canvas.create_image(400, random.randint(200, 300), image=pipe_img)]
    birdx, birdy = 250, 250
    img = Image.open('BirdImage.png')
    img = img.resize((65, 65))
    bird_img = ImageTk.PhotoImage(img)
    bird = canvas.create_image(birdx, birdy, image=bird_img)
    img2 = Image.open('flappy-bird-background.jpg')
    background_img = ImageTk.PhotoImage(img2)
    background = canvas.create_image(0, 200, image=background_img)
    floor = canvas.create_rectangle(0, 450, 500, 500, fill="#eee0a3", \
                                    outline="#60c966", width=10)
    acceleration = 0.5
    velocity = 0
    lost = None
    again = None
    hello.forget()
    play.forget()
    screen.bind('<space>', jump)
    screen.bind('<Up>', jump)
    screen.bind('<Button-1>', jump)
    clock()

intro = 'Hello, and welcome to Oiseau Battant \naka Flappy Bird 2.0! Try to get \nthe bird across as many pipes as \npossible by making it jump, using \nthe space key, the upward arrow key, \nor left-clicking the mouse.'
hello = tk.Label(screen, text=intro, font=('Courier', 14), fg='black', bg='#068591')
hello.pack()
play = tk.Button(screen, text='Press to start playing!', font=('Courier', 14), fg='red', bg='#068591', command=go)
play.pack()
screen.mainloop()
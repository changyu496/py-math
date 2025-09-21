from turtle import *
shape('turtle')
speed(0)
# forward(100)
# right(90)
# forward(100)
# right(90)
# forward(100)
# right(90)
# forward(100)

def square(side_length=100):
    for i in range(4):
        forward(side_length)
        right(90)

def triangle(side_length=100):
    for i in range(3):
        forward(side_length)
        right(120)

def polygon(side_length=100,num_sides=4):
    for i in range(num_sides):
        forward(side_length)        
        right(360/num_sides)

def draw_square_spiral():
    for i in range(60):
        square(5+i*5)
        right(5)

def star(side_length=100):
    for i in range(5):
        forward(side_length)
        right(144)

# square(200)
# triangle(300)
# polygon(100,3)
# draw_square_spiral()

star()


done()
class vehical: #1.super class having the many superclasses
    def __init__(self):
        print("vehicle moving from one place to another place")

class bike(vehical):
    def move(self):
        print("bike are used for ridingd")

class car(vehical):
    def drive(self):
        print("car are used for drive")

class Cycle(vehical):
    def paddle(self):
        print("we paddle the cycle")

#main class
vehical()

#heirarchical 1
b = bike()
b.move()

#heirarchical 2
c = car()
c.drive()

#heirarchical 3
d = Cycle()
d.paddle()
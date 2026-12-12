import turtle
import math

class SolarSystem:
    def __init__(self, width, height):
        self.__theSun = None
        self.__planets = []
        self.__ssTurtle = turtle.Turtle()
        self.__ssTurtle.hideturtle()
        self.__ssScreen = turtle.Screen()
        self.__ssScreen.setworldcoordinates(-width/2.0, -height/2.0,
                                             width/2.0, height/2.0)

    def addPlanet(self, aPlanet):
        self.__planets.append(aPlanet)

    def addSun(self, aSun):
        self.__theSun = aSun

    def showPlanets(self):
        for aPlanet in self.__planets:
            print(aPlanet)

    def showPlanetsByDistance(self):
        planets = sorted(
            self.__planets,
            key=lambda planet: math.hypot(
                planet.getXPos() - self.__theSun.getXPos(),
                planet.getYPos() - self.__theSun.getYPos(),
            ),
            reverse=True,
        )
        for aPlanet in planets:
            print(aPlanet.getName())
        print(self.__theSun.getName())

    def movePlanets(self):
        G = .1
        dt = .001

        for p in self.__planets:
            p.moveTo(p.getXPos() + dt * p.getXVel(),
                     p.getYPos() + dt * p.getYVel())

            rX = self.__theSun.getXPos() - p.getXPos()
            rY = self.__theSun.getYPos() - p.getYPos()
          
            r = math.sqrt(rX**2 + rY**2)

            accX = G * self.__theSun.getMass() * rX/r**3
            accY = G * self.__theSun.getMass() * rY/r**3

            p.setXVel(p.getXVel() + dt * accX)
            p.setYVel(p.getYVel() + dt * accY) 


    def freeze(self):
        self.__ssScreen.exitonclick() 

class Sun:
   def __init__(self, iName, iRad, iM, iTemp):
       self.__name = iName
       self.__radius = iRad
       self.__mass = iM
       self.__temp = iTemp
       self.__x = 0
       self.__y = 0

       self.__sTurtle = turtle.Turtle()
       self.__sTurtle.shape("circle")
       self.__sTurtle.color("yellow")

   def getMass(self):
       return self.__mass

   def getName(self):
       return self.__name

   #other methods as before

   def getXPos(self):
       return self.__x

   def getYPos(self):
       return self.__y

class Planet:
    def __init__(self, iName, iRad, iM, iDist, iVx, iVy, iC):
        self.__name = iName
        self.__radius = iRad
        self.__mass = iM
        self.__distance = iDist
        self.__velX = iVx
        self.__velY = iVy 

        self.__x = self.__distance
        self.__y = 0
        self.__color = iC
        self.__moons = []

        self.__pTurtle = turtle.Turtle()

        self.__pTurtle.color(self.__color)
        self.__pTurtle.shape("circle")
        self.__pTurtle.turtlesize(self.__radius / 50, self.__radius / 50)

        self.__pTurtle.up()
        self.__pTurtle.goto(self.__x,self.__y)
        self.__pTurtle.down()

    def getName(self):
        return self.__name

    def addMoon(self, aMoon):
        self.__moons.append(aMoon)
        aMoon.moveAround(self.__x, self.__y)

    #other methods as before

    def getXPos(self):
        return self.__x

    def getYPos(self):
        return self.__y

    def moveTo(self, newX, newY):
        self.__x = newX
        self.__y = newY
        self.__pTurtle.goto(self.__x, self.__y)
        for aMoon in self.__moons:
            aMoon.moveAround(self.__x, self.__y)

    def getXVel(self):
        return self.__velX

    def getYVel(self):
        return self.__velY

    def setXVel(self, newVx):
        self.__velX = newVx

    def setYVel(self, newVy):
        self.__velY = newVy 


class Moon:
    def __init__(self, iName, iRad, iDistance, iColor="gray"):
        self.__name = iName
        self.__distance = iDistance
        self.__angle = 0
        self.__angularStep = 0.05
        self.__moonTurtle = turtle.Turtle()
        self.__moonTurtle.color(iColor)
        self.__moonTurtle.shape("circle")
        self.__moonTurtle.turtlesize(iRad / 50, iRad / 50)
        self.__moonTurtle.up()

    def getName(self):
        return self.__name

    def moveAround(self, planetX, planetY):
        moonX = planetX + self.__distance * math.cos(self.__angle)
        moonY = planetY + self.__distance * math.sin(self.__angle)
        self.__moonTurtle.goto(moonX, moonY)
        self.__angle += self.__angularStep

def createSSandAnimate():
   ss = SolarSystem(2, 2)

   sun = Sun("Sun", 5000, 10, 5800)
   ss.addSun(sun)

   m = Planet("Mercury", 19.5, 1000, .25, 0, 2, "blue")
   ss.addPlanet(m)

   m = Planet("Earth", 47.5, 5000, 0.3, 0, 2.0, "green")
   m.addMoon(Moon("Moon", 6, 0.08))
   ss.addPlanet(m)

   m = Planet("Mars", 50, 9000, 0.5, 0, 1.63, "red")
   ss.addPlanet(m)

   m = Planet("Jupiter", 100, 49000, 0.7, 0, 1, "black")
   ss.addPlanet(m)

   ss.showPlanetsByDistance()

   numTimePeriods = 2000
   for aMove in range(numTimePeriods):
        ss.movePlanets()

   ss.freeze()

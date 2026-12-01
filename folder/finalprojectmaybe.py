import math as m
import tkinter as tk
import Vectors as v
from pynput import keyboard
import turtle as tt

turt = tt.Turtle()
turt.hideturtle()
screen = tt.Screen()
turt.speed(0)
turt.up()


    
#root = tk.Tk()
#root.title('thingy')
#root.geometry('620x480')
#Def Angles(v):  
    #ang = vector(0,0,0)
    #for

CamPos = v.vector(100,100,50,'row')
CamAng = v.vector(0,m.pi/2,'row')
#spherical coordinates for a unit vector
CamPoint = v.vector(0,0,0,'row')
#unit vector where cam points
CrossCam = v.vector(0,0,0,'row')
#vector pointing perpendicular to CamPoint
CamFOVSide = m.pi/4
CamFOVVertical = m.pi/6
CamXSensitivity = 10
#how fast the camera moves horizontally
CamYSensitivity = 10
#hot fast the camera moves vertically


def CircToEu(u):
    VectorOut = v.vector(m.cos(u.e0)*m.sin(u.e1),m.sin(u.e0)*m.sin(u.e1),m.cos(u.e1),'row')

    return VectorOut
#converts a vector in circular coordinates to a vector in standard euclidian coordinates

def DiffForImg(theta):
    global CrossX
    global CrossY
    global d
    global CamPoint
    global Diff
    global c
    RotCross = v.scalarmult(c,v.add(v.scalarmult(m.cos(theta),CrossX),v.scalarmult(m.sin(theta),CrossY)))
    return v.mag(v.subtract(Diff,v.add(v.scalarmult(d,CamPoint),RotCross)))    
#Used to find the vector that corresponds to the right x and y later in image drawing
#that probably makes no sense but this is hard to explain
    
def UpdateCamPoint():
    global CamPoint
    global CamAng
    global CrossX
    global CrossY
    CamPoint = CircToEu(CamAng)
    CamAng.e1 += m.pi/2
    Vector1 = CircToEu(CamAng)
    CamAng.e1 += -m.pi/2
    CamAng.e0 += m.pi/2
    Vector2 = CircToEu(CamAng)
    CamAng.e0 += -m.pi/2
    CrossX = v.cross(Vector1,CamPoint)
    CrossY = Vector1 
    #print(CamPoint.comp)
    #print(Vector1.comp)
    #print(CrossCam.comp)
    
UpdateCamPoint()


def UpdateImage():
    global turt
    global CamPos
    global CamAng
    global CamPoint
    global CrossX
    global CrossY
    global Diff
    global d
    global c
    turt.hideturtle()
    screen.reset()
    turt.hideturtle()
    screen.tracer(0)
    ObjectFile = open('PythonProjectData.txt')
    for index1,line in enumerate(ObjectFile):
        linelist = line.split(',')
        #print(linelist)
        linelist[-1] = linelist[-1][0:-1]
        #print(linelist)
        #print('hi')
        if len(linelist) != 1:
            for index,value in enumerate(linelist):
                #print(value)
                linelist[index] = float(value)
            linelist.append('row')
            
            PointVect = v.vector(tuple(linelist))
            Diff = v.subtract(CamPos,PointVect)
            theta = 0
            
            if v.angle(Diff,CamPoint) > m.pi/2:
                print('meow')
                
            else:
    
                d = v.mag(Diff)*m.cos(v.angle(Diff,CamPoint))
                c = m.sqrt(v.mag(Diff)**2 - d**2)
                
                diff = DiffForImg(theta)

                theta1 = 2*m.asin(diff/(2*c))
                print(DiffForImg(theta+theta1))
                print(DiffForImg(theta-theta1))
                if DiffForImg(theta+theta1) == 0:

                    theta += theta1
                    diff = 0
                elif DiffForImg(theta-theta1) == 0:
                    theta += -theta1
                    diff = 0

            
                #print(difference2)
                #print('theta' +' '+str(theta))
                #print('theta2' +' ' + str(theta2))
                x = c * m.cos(theta)
                y = c * m.sin(theta)
                if index1 == 0:
                    turt.up()
                    #turt.stamp()
                    turt.goto(x,y)
                else:
                    turt.down()
                    #turt.stamp()
                    turt.goto(x,y)
                

                #turt.goto(2*v.vectdist(CamPos,linelist)*m.cos(v.angle(CamPoint,linelist))*m.tan(CamFOVSide),2*v.vectdist(CamPos,linelist)*m.cos(v.angle(CamPoint,linelist))*m.tan(CamFOVVertical)
                screen.update()
            
        
UpdateImage()


def MoveCamForward():
    global CamPos
    global CamPoint
    #print(CamPos.comp)
    CamPos = v.add(CamPos,v.scalarmult(10,CamPoint))
    #print(CamPos.comp)
    UpdateImage()

def MoveCamBackward():
    global CamPos
    global CamPoint
    #print(CamPos.comp)
    CamPos = v.add(CamPos,v.scalarmult(-10,CamPoint))
    #print(CamPos.comp)
    UpdateImage()

def MoveCamRight():
    global CamPos
    global CamPoint
    #print(CamPos.comp)
    CamPos = v.add(CamPos,v.scalarmult(-10,CrossX))
    #print(CamPos.comp)
    UpdateCamPoint()
    UpdateImage()

def MoveCamLeft():
    global CamPos
    global CamPoint
    #print(CamPos.comp)
    CamPos = v.add(CamPos,v.scalarmult(10,CrossX))
    #print(CamPos.comp)
    UpdateCamPoint()
    UpdateImage()

def PanCamUp():
    global CamAng
    global CamPoint
    #print(CamPoint.comp)
    if CamAng.e1 != 0 and not(CamAng.e1 - CamYSensitivity*m.pi/180 < 0):
        CamAng = v.vector(CamAng.e0,CamAng.e1 - CamYSensitivity*m.pi/180,'row')
    #print(CamPoint.comp)
    UpdateCamPoint()
    UpdateImage()
    
def PanCamDown():
    global CamAng
    global CamPoint
    #print(CamPoint.comp)
    if CamAng.e1 != m.pi and not(CamAng.e1 + CamYSensitivity*m.pi/180 > m.pi):
        CamAng = v.vector(CamAng.e0,CamAng.e1 + CamYSensitivity*m.pi/180,'row')
    #print(CamPoint.comp)
    UpdateCamPoint()
    UpdateImage()
    
def PanCamRight():
    global CamAng
    global CamPoint
    #print(CamPoint.comp)
    CamAng = v.vector(CamAng.e0 - CamXSensitivity*m.pi/180,CamAng.e1,'row')
    UpdateCamPoint()
    #print(CamPoint.comp)
    UpdateImage()
    
def PanCamLeft():
    global CamAng
    global CamPoint
    #print(CamPoint.comp)
    CamAng = v.vector(CamAng.e0 + CamXSensitivity*m.pi/180,CamAng.e1,'row')
    UpdateCamPoint()
    #print(CamPoint.comp)
    UpdateImage()
    


screen.listen()
screen.onkeypress(MoveCamForward,'w')
screen.onkeypress(MoveCamBackward,'s')
screen.onkeypress(MoveCamRight,'d')
screen.onkeypress(MoveCamLeft,'a')
screen.onkeypress(PanCamUp,'Up')
screen.onkeypress(PanCamDown,'Down')
screen.onkeypress(PanCamRight,'Right')
screen.onkeypress(PanCamLeft,'Left')




            



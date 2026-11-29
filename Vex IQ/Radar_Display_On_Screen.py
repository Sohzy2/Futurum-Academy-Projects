# Motor Gear Ratio was 1:3, so that's why we have the 540. This will ping and draw a line. Pretty fun.

#region VEXcode Generated Robot Configuration
from vex import *
import urandom
import math

# Brain should be defined by default
brain=Brain()

# Robot configuration code
brain_inertial = Inertial()
distance_6 = Distance(Ports.PORT6)
motor_1 = Motor(Ports.PORT1, False)



# generating and setting random seed
def initializeRandomSeed():
    wait(100, MSEC)
    xaxis = brain_inertial.acceleration(XAXIS) * 1000
    yaxis = brain_inertial.acceleration(YAXIS) * 1000
    zaxis = brain_inertial.acceleration(ZAXIS) * 1000
    systemTime = brain.timer.system() * 100
    urandom.seed(int(xaxis + yaxis + zaxis + systemTime)) 
    
# Initialize random seed 
initializeRandomSeed()

#endregion VEXcode Generated Robot Configuration

myVariable = 0
AngleOfSensor = 0
DistanceDetectedScal = 0
Opposite = 0
Adjacent = 0

def when_started1():
    global myVariable, AngleOfSensor, DistanceDetectedScal, Opposite, Adjacent
    motor_1.set_position(0, DEGREES)
    brain.screen.set_pen_width(1)
    brain.screen.draw_circle(80, 105, 80)
    brain.screen.draw_line(0, 105, 159, 105)
    brain.screen.draw_line(80, 0, 80, 107)
    while True:
        motor_1.spin_for(FORWARD, 10, DEGREES)
        wait(0.5, SECONDS)
        if motor_1.position(DEGREES) >= 540:
            motor_1.set_velocity(100, PERCENT)
            motor_1.spin_for(REVERSE, 540, DEGREES)
            brain.screen.clear_screen()
            brain.screen.draw_circle(80, 105, 80)
            brain.screen.draw_line(0, 105, 159, 105)
            brain.screen.draw_line(80, 0, 80, 107)
        wait(20, MSEC)

def when_started2():
    global myVariable, AngleOfSensor, DistanceDetectedScal, Opposite, Adjacent
    while True:
        AngleOfSensor = (motor_1.position(DEGREES) / 540) * 180
        DistanceDetectedScal = (distance_6.object_distance(MM) / 2000) * 300
        Opposite = DistanceDetectedScal * math.sin(AngleOfSensor / 180.0 * math.pi)
        Adjacent = DistanceDetectedScal * math.cos(AngleOfSensor / 180.0 * math.pi)
        brain.screen.draw_pixel(80 - Adjacent, 105 - Opposite)
        wait(20, MSEC)

ws2 = Thread( when_started2 )
when_started1()

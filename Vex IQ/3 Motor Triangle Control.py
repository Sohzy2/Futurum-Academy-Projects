# Did this for a kid who was asking.
# Kinda works. just kinds.


#region VEXcode Generated Robot Configuration
from vex import *
import urandom
import math

# Brain should be defined by default
brain=Brain()

# Robot configuration code
brain_inertial = Inertial()
motor_1 = Motor(Ports.PORT1, False)
motor_2 = Motor(Ports.PORT2, False)
motor_3 = Motor(Ports.PORT3, False)
controller = Controller()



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

screen_precision = 0
console_precision = 0
myVariable = 0

def when_started1():
    global myVariable, screen_precision, console_precision
    while True:
        if not controller.axisA.position() == 0:
            brain.screen.print(math.atan(controller.axisB.position() / controller.axisA.position()) / math.pi * 180, precision=screen_precision)
            brain.screen.next_row()
            wait(0.1, SECONDS)
            brain.screen.clear_screen()
            brain.screen.set_cursor(1, 1)
        wait(20, MSEC)

def when_started2():
    global myVariable, screen_precision, console_precision
    while True:
        if not controller.axisA.position() == 0:
            motor_1.set_velocity((math.sin((math.atan(controller.axisB.position() / controller.axisA.position()) / math.pi * 180 - 120) / 180.0 * math.pi) * 100), PERCENT)
            motor_2.set_velocity((math.sin((math.atan(controller.axisB.position() / controller.axisA.position()) / math.pi * 180 + 120) / 180.0 * math.pi) * 100), PERCENT)
            motor_3.set_velocity((math.sin((math.atan(controller.axisB.position() / controller.axisA.position()) / math.pi * 180) / 180.0 * math.pi) * 100), PERCENT)
            motor_1.spin(FORWARD)
            motor_2.spin(FORWARD)
            motor_3.spin(FORWARD)
        elif controller.axisA.position() == 0:
            motor_1.set_velocity(controller.axisB.position(), PERCENT)
            motor_2.set_velocity(controller.axisB.position(), PERCENT)
            motor_3.set_velocity(controller.axisB.position(), PERCENT)
            motor_1.spin(FORWARD)
            motor_2.spin(FORWARD)
            motor_3.spin(FORWARD)
        else:
            motor_1.stop()
            motor_2.stop()
            motor_3.stop()
        wait(20, MSEC)

ws2 = Thread( when_started2 )
when_started1()

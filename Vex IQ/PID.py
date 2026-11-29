#region VEXcode Generated Robot Configuration
from vex import *
import urandom
import math

# Brain should be defined by default
brain=Brain()

# Robot configuration code
brain_inertial = Inertial()
motor_6 = Motor(Ports.PORT6, False)
distance_1 = Distance(Ports.PORT1)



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

# ------------------------------------------
# 
# 	Project:      VEXcode Project
# 	Author:       VEX
# 	Created:
# 	Description:  VEXcode IQ Python Project
# 
# ------------------------------------------

# Library imports
from vex import *

# Begin project code
def when_started1():
    global target , error , degree, lastError, d, maxDegree, kp, kd
    wait(1, SECONDS)
    motor_6.set_stopping(HOLD)
    motor_6.set_position(0, DEGREES)
    target = 60
    error = target - distance_1.object_distance(MM)
    lastError = error
    kp = 0.3
    kd = 0.4
    maxDegree = kp * (170 - target) + kd * 170
    while True:
        error = target - distance_1.object_distance(MM)
        d = error - lastError 
        lastError = error
        degree = kp * error + kd * d
        # degree = (degree / maxDegree) * 35
        if math.fabs(error) < 20:
            motor_6.set_velocity(100, PERCENT)
            motor_6.spin_to_position(0, DEGREES)
        else:
            motor_6.set_velocity(30, PERCENT)
            motor_6.spin_to_position(degree, DEGREES, wait=False)
        wait(20, MSEC)

when_started1()
        

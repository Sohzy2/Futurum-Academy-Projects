# Python code, converted from block coding, for WRO. Code is snippets, as the goal was to create tools for the kids to use to code to complete the competition.



import rcu, sensor, motor, move, trace, math
var_WheelDiameter = 0
var_WheelCircumference = 0
var_CarWidth = 0
var_CarTurning_Circumference = 0
var_DegreeOfWheelTurnsForCar360Turn = 0
list_ColourOrderOfNotes = []
list_ColourOrderOFNotes02 = []
var_start_yaw = 0
var_NoOfRotationsInDegrees = 0
var_LeftMinusRight = 0
var_SeeBlackLine = 0
var_ListIndex = 0
var_LinesPassed = 0

def Setup():
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02
    motor.SetMotorCode(1)
    motor.SetMotorCode(4)
    move.SetMoveInitialize(1, 4,"left_reversal")
    trace.SetTraceV2I2AllColor(1, 7)
    rcu.SetFontSize(0)
    sensor.SetAHRS(2, 1)
    rcu.SetWaitForTime(3)
    var_WheelDiameter = 65
    var_WheelCircumference = 3.14 * var_WheelDiameter
    var_CarWidth = 115
    var_CarTurning_Circumference = 3.14 * var_CarWidth
    var_DegreeOfWheelTurnsForCar360Turn = (var_CarTurning_Circumference / var_WheelCircumference) * 360
    del list_ColourOrderOfNotes[:]
    del list_ColourOrderOFNotes02[:]
    sensor.SetLightSensorLed(4, 1)
    motor.SetMotorDirection(2, 0)
    motor.SetMotorDirection(3, 1)

def Align_to_Line():
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02
    while not((trace.GetTraceV2I2C(1, 24) < 90)):
        if ((trace.GetTraceV2I2C(1, 27) < 100) or (trace.GetTraceV2I2C(1, 26) < 100)):
            move.SetMoveRun("turnright", 20)
        if ((trace.GetTraceV2I2C(1, 21) < 100) or (trace.GetTraceV2I2C(1, 22) < 100)):
            move.SetMoveRun("turnleft", 20)
    move.SetMoveStop()

def Turn_Anti_Clockwise_for_Degrees_using_Inertia_Sensor_at_Speed(Degrees, Speed):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw
    var_start_yaw = sensor.GetAHRS(2, 3, 0)
    while not((((Degrees * 10) - (math.fabs((sensor.GetAHRS(2, 3, 0) - var_start_yaw)))) < 0)):
        move.SetMoveSpeed(0 - Speed, Speed)
    move.SetMoveStop()

def Turn_Anti_Clockwise_for_Using_Wheel_Circumference_at_Speed(Degrees, Speed):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw
    move.SetMoveRunAngle("turnleft", Speed, var_DegreeOfWheelTurnsForCar360Turn * (Degrees / 360))

def Turn_Clockwise_for_Degrees_using_Inertia_Sensor_at_Speed(Degrees, Speed):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw
    var_start_yaw = sensor.GetAHRS(2, 3, 0)
    while not((((Degrees * 10) - (math.fabs((sensor.GetAHRS(2, 3, 0) - var_start_yaw)))) < 0)):
        move.SetMoveSpeed(Speed, 0 - Speed)
    move.SetMoveStop()

def Turn_Clockwise_for_Using_Wheel_Circumference_at_Speed(Degrees, Speed):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw
    move.SetMoveRunAngle("turnright", Speed, var_DegreeOfWheelTurnsForCar360Turn * (Degrees / 360))

def Move_Backwards_for_mm_at_speed(Distance, Speed):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw
    move.SetMoveRunAngle("backward", Speed, (Distance / var_WheelCircumference) * 360)

def Middle_Sensor_Line_Following_at_for_mm_at_and(Speed, Distance, Sensitivity, Multiplier):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight
    motor.SetMotorCode(1)
    motor.SetMotorCode(4)
    var_NoOfRotationsInDegrees = (Distance / var_WheelCircumference) * 360
    while not((((motor.GetMotorCode(1) + motor.GetMotorCode(4)) / 2) > var_NoOfRotationsInDegrees)):
        var_LeftMinusRight = trace.GetTraceV2I2C(1, 23) - trace.GetTraceV2I2C(1, 25)
        if ((math.fabs(var_LeftMinusRight)) < Sensitivity):
            motor.SetMotor(1, Speed)
            motor.SetMotor(4, Speed)
        else:
            motor.SetMotor(1, Speed + (var_LeftMinusRight * Multiplier))
            motor.SetMotor(4, Speed - (var_LeftMinusRight * Multiplier))
    move.SetMoveStop()

def Move_forwards_for_mm_at_speed(Distance, Speed):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight
    move.SetMoveRunAngle("forward", Speed, (Distance / var_WheelCircumference) * 360)

def Open_Claw():
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight
    motor.SetMotorAngleDelay(2, 50, 100)
    motor.SetMotorAngleDelay(3, 50, 100)

def Close_Claw():
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight
    motor.SetMotorAngleDelay(2, -50, 120)
    motor.SetMotorAngleDelay(3, -50, 120)

def Left_Sensor_Line_Following_at_for_mm_at_and(Speed, Distance, Sensitivity, Multiplier):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight
    motor.SetMotorCode(1)
    motor.SetMotorCode(4)
    var_NoOfRotationsInDegrees = (Distance / var_WheelCircumference) * 360
    while not((((motor.GetMotorCode(1) + motor.GetMotorCode(4)) / 2) > var_NoOfRotationsInDegrees)):
        var_LeftMinusRight = trace.GetTraceV2I2C(1, 22) - trace.GetTraceV2I2C(1, 24)
        if ((math.fabs(var_LeftMinusRight)) < Sensitivity):
            motor.SetMotor(1, Speed)
            motor.SetMotor(4, Speed)
        else:
            motor.SetMotor(1, Speed + (var_LeftMinusRight * Multiplier))
            motor.SetMotor(4, Speed - (var_LeftMinusRight * Multiplier))
    move.SetMoveStop()

def Follow_Line_until_T_Stop_at_at_and(Speed, Sensitivity, Multiplier):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight
    motor.SetMotorCode(1)
    motor.SetMotorCode(4)
    while not(((trace.GetTraceV2I2C(1, 22) < 100) and ((trace.GetTraceV2I2C(1, 23) < 100) and ((trace.GetTraceV2I2C(1, 24) < 100) and ((trace.GetTraceV2I2C(1, 25) < 100) and (trace.GetTraceV2I2C(1, 26) < 100)))))):
        var_LeftMinusRight = trace.GetTraceV2I2C(1, 23) - trace.GetTraceV2I2C(1, 25)
        if ((math.fabs(var_LeftMinusRight)) < Sensitivity):
            motor.SetMotor(1, Speed)
            motor.SetMotor(4, Speed)
        else:
            motor.SetMotor(1, Speed + (var_LeftMinusRight * Multiplier))
            motor.SetMotor(4, Speed - (var_LeftMinusRight * Multiplier))
    move.SetMoveStop()

def Detecting_Coloured_Notes():
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight,var_SeeBlackLine,var_ListIndex
    motor.SetMotorCode(1)
    motor.SetMotorCode(4)
    while not(((trace.GetTraceV2I2C(1, 21) < 100) and ((trace.GetTraceV2I2C(1, 22) < 100) and ((trace.GetTraceV2I2C(1, 23) < 100) and ((trace.GetTraceV2I2C(1, 24) < 100) and (trace.GetTraceV2I2C(1, 25) < 100)))))):
        var_LeftMinusRight = trace.GetTraceV2I2C(1, 22) - trace.GetTraceV2I2C(1, 24)
        if ((math.fabs(var_LeftMinusRight)) < 20):
            motor.SetMotor(1, 20)
            motor.SetMotor(4, 20)
        else:
            motor.SetMotor(1, 20 + (var_LeftMinusRight * 0.1))
            motor.SetMotor(4, 20 - (var_LeftMinusRight * 0.1))
        if (((trace.GetTraceV2I2C(1, 27) < 100) and (trace.GetTraceV2I2C(1, 26) < 90)) and (var_SeeBlackLine == 0)):
            var_SeeBlackLine = 1
            rcu.SetInSound(523,(0.1 * 1000))
            move.SetMoveStop()
            Colour_Recognition()
            move.SetMoveRunAngle("forward", 20, 45)
        else:
            var_SeeBlackLine = 0
    move.SetMoveStop()
    rcu.SetDisplayVar(1, len(list_ColourOrderOFNotes02), 0xFFE0, 0x0000)
    var_ListIndex = 1
    while not((var_ListIndex == (len(list_ColourOrderOFNotes02) + 1))):
        rcu.SetDisplayString(var_ListIndex + 1, list_ColourOrderOFNotes02[var_ListIndex - 1], 0xFFE0, 0x0000)
        var_ListIndex += 1

def Colour_Recognition():
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight,var_SeeBlackLine,var_ListIndex
    if ((sensor.GetColorSensor(4, 4) == 1) and (not((len(list_ColourOrderOFNotes02) == 3)))):
        list_ColourOrderOfNotes.append(4)
        list_ColourOrderOFNotes02.append("Yellow")
    else:
        if (sensor.GetColorSensor(4, 4) == 1):
            list_ColourOrderOfNotes.append(1)
            list_ColourOrderOFNotes02.append("Red")
        else:
            if (sensor.GetColorSensor(4, 4) == 2):
                list_ColourOrderOfNotes.append(2)
                list_ColourOrderOFNotes02.append("Green")
            else:
                if (sensor.GetColorSensor(4, 4) == 3):
                    list_ColourOrderOfNotes.append(3)
                    list_ColourOrderOFNotes02.append("Blue")
                else:
                    if (sensor.GetColorSensor(4, 4) == 5):
                        list_ColourOrderOfNotes.append(5)
                        list_ColourOrderOFNotes02.append("Black")
                    else:
                        if (sensor.GetColorSensor(4, 4) == 6):
                            list_ColourOrderOfNotes.append(6)
                            list_ColourOrderOFNotes02.append("White")

def Follow_Line_until_at_Speed_at_Sensitivity_and_Multiplier(Line, speed, Sensi, Multiplier):
    global var_WheelDiameter,var_WheelCircumference,var_CarWidth,var_CarTurning_Circumference,var_DegreeOfWheelTurnsForCar360Turn,list_ColourOrderOfNotes,list_ColourOrderOFNotes02,var_start_yaw,var_NoOfRotationsInDegrees,var_LeftMinusRight,var_SeeBlackLine,var_ListIndex,var_LinesPassed
    motor.SetMotorCode(1)
    motor.SetMotorCode(4)
    var_LinesPassed = 0
    while not((var_LinesPassed == Line)):
        var_LeftMinusRight = trace.GetTraceV2I2C(1, 23) - trace.GetTraceV2I2C(1, 25)
        if ((math.fabs(var_LeftMinusRight)) < Sensi):
            motor.SetMotor(1, speed)
            motor.SetMotor(4, speed)
        else:
            motor.SetMotor(1, speed + (var_LeftMinusRight * Multiplier))
            motor.SetMotor(4, speed - (var_LeftMinusRight * Multiplier))
        if (((trace.GetTraceV2I2C(1, 21) < 100) and (trace.GetTraceV2I2C(1, 22) < 90)) and (var_SeeBlackLine == 0)):
            var_SeeBlackLine = 1
            rcu.SetInSound(523,(0.1 * 1000))
            var_LinesPassed += 1
            move.SetMoveRunAngle("forward", speed, 45)
        else:
            var_SeeBlackLine = 0
    move.SetMoveStop()

def task1():
    Setup()
    rcu.SoundStartBeep(1)
    while not(rcu.GetTouch(3)):
        pass
    Detecting_Coloured_Notes()
    Follow_Line_until_at_Speed_at_Sensitivity_and_Multiplier(1, 20, 20, 0.1)

task1()

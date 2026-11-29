// Comments when uploading this:
// This works, but can still be improved on. 
// Will have to manually change the turning radius, and this is not changable with the controller. 
// Can be improved with that. 
// ALSO, this is converted from Block coding, and so will need to test to see if this works



#pragma region VEXcode Generated Robot Configuration
// Make sure all required headers are included.
#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <math.h>
#include <string.h>


#include "vex.h"

using namespace vex;

// Brain should be defined by default
brain Brain;


// START IQ MACROS
#define waitUntil(condition)                                                   \
  do {                                                                         \
    wait(5, msec);                                                             \
  } while (!(condition))

#define repeat(iterations)                                                     \
  for (int iterator = 0; iterator < iterations; iterator++)
// END IQ MACROS


// Robot configuration code.
inertial BrainInertial = inertial();
motor Motor1 = motor(PORT1, false);
motor Motor6 = motor(PORT6, true);


// generating and setting random seed
void initializeRandomSeed(){
  wait(100,msec);
  double xAxis = BrainInertial.acceleration(xaxis) * 1000;
  double yAxis = BrainInertial.acceleration(yaxis) * 1000;
  double zAxis = BrainInertial.acceleration(zaxis) * 1000;
  // Combine these values into a single integer
  int seed = int(
    xAxis + yAxis + zAxis
  );
  // Set the seed
  srand(seed); 
}



void vexcodeInit() {

  // Initializing random seed.
  initializeRandomSeed(); 
}

#pragma endregion VEXcode Generated Robot Configuration

// Include the IQ Library
#include "vex.h"
  
// Allows for easier use of the VEX Library
using namespace vex;

int Screen_precision = 0, Console_precision = 0;

float myVariable, TurningRadius, OuterWheel, InnerWheelCircumfere, OuterWheelCircumfere, HalfCarLength, TimeTaken, OWTurningSpeed, IWTurningSpeed, TurningDegree;

event TURNING = event();

// Used to find the format string for printing numbers with the
// desired number of decimal places
const char* printToScreen_numberFormat() {
  // look at the current precision setting to find the format string
  switch(Screen_precision){
    case 0:  return "%.0f"; // 0 decimal places (1)
    case 1:  return "%.1f"; // 1 decimal place  (0.1)
    case 2:  return "%.2f"; // 2 decimal places (0.01)
    case 3:  return "%.3f"; // 3 decimal places (0.001)
    default: return "%f"; // use the print system default for everthing else
  }
}

// "when started" hat block
int whenStarted1() {
  TurningDegree = 90.0;
  TimeTaken = 20.0;
  TurningRadius = 200.0;
  HalfCarLength = 80.0;
  OuterWheelCircumfere = (22.0 / 7.0) * ((TurningRadius + HalfCarLength) * 2.0);
  InnerWheelCircumfere = (22.0 / 7.0) * ((TurningRadius - HalfCarLength) * 2.0);
  OWTurningSpeed = OuterWheelCircumfere / TimeTaken;
  IWTurningSpeed = InnerWheelCircumfere / TimeTaken;
  Brain.Screen.print(printToScreen_numberFormat(), static_cast<float>(TurningDegree));
  Brain.Screen.newLine();
  Brain.Screen.print(printToScreen_numberFormat(), static_cast<float>(OWTurningSpeed));
  Brain.Screen.newLine();
  Brain.Screen.print(printToScreen_numberFormat(), static_cast<float>(IWTurningSpeed));
  Brain.Screen.newLine();
  Brain.Screen.print(printToScreen_numberFormat(), static_cast<float>((IWTurningSpeed / OWTurningSpeed) * 100.0));
  Brain.Screen.newLine();
  Brain.Screen.print(printToScreen_numberFormat(), static_cast<float>((InnerWheelCircumfere / OuterWheelCircumfere) * 100.0));
  Brain.Screen.newLine();
  Motor1.setVelocity(100.0, percent);
  Motor6.setVelocity(((InnerWheelCircumfere / OuterWheelCircumfere) * 100.0), percent);
  TURNING.broadcast();
  return 0;
}

// "when I receive TURNING" hat block
void onevent_TURNING_0() {
  Motor6.spin(forward);
  waitUntil((TurningDegree < BrainInertial.rotation()));
  Motor6.stop();
}

// "when I receive TURNING" hat block
void onevent_TURNING_1() {
  Motor1.spin(forward);
  waitUntil((TurningDegree < BrainInertial.rotation()));
  Motor1.stop();
}


int main() {
  // Initializing Robot Configuration. DO NOT REMOVE!
  vexcodeInit();

  // register event handlers
  TURNING(onevent_TURNING_0);
  TURNING(onevent_TURNING_1);

  wait(15, msec);
  whenStarted1();
}

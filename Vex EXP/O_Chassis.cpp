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


// START EXP MACROS
#define waitUntil(condition)                                                   \
  do {                                                                         \
    wait(5, msec);                                                             \
  } while (!(condition))

#define repeat(iterations)                                                     \
  for (int iterator = 0; iterator < iterations; iterator++)
// END EXP MACROS


// Robot configuration code.
inertial BrainInertial = inertial();
motor LeftFront = motor(PORT1, false);

motor RightFront = motor(PORT5, false);

motor LeftBack = motor(PORT6, false);

motor RightBack = motor(PORT10, false);

controller Controller = controller();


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


// define variable for remote controller enable/disable
bool RemoteControlCodeEnabled = true;

#pragma endregion VEXcode Generated Robot Configuration
/*----------------------------------------------------------------------------*/
/*                                                                            */
/*    Module:       main.cpp                                                  */
/*    Author:       {author}                                                  */
/*    Created:      {date}                                                    */
/*    Description:  EXP project                                               */
/*                                                                            */
/*----------------------------------------------------------------------------*/

// Include the VEX Library
#include "vex.h"
  
// Allows for easier use of the VEX Library
using namespace vex;

int main() {
  // Initializing Robot Configuration. DO NOT REMOVE!
  vexcodeInit();
  // Begin project code

  double sensi = 1.0;



  while (1) {
    LeftFront.setVelocity((Controller.Axis4.position()+Controller.Axis1.position()+Controller.Axis2.position())*sensi, percent);
    RightFront.setVelocity((Controller.Axis4.position()+Controller.Axis1.position()-Controller.Axis2.position())*sensi, percent);
    LeftBack.setVelocity((Controller.Axis4.position()-Controller.Axis1.position()+Controller.Axis2.position())*sensi, percent);
    RightBack.setVelocity((Controller.Axis4.position()-Controller.Axis1.position()-Controller.Axis2.position())*sensi, percent);
    LeftFront.spin(forward);
    LeftBack.spin(forward);
    RightFront.spin(forward);
    RightBack.spin(forward);

    Brain.Screen.print(sensi);
    wait(0.1, seconds);
    Brain.Screen.clearScreen();
    Brain.Screen.setCursor(1, 1);

    if (Controller.ButtonUp.pressing()) {
    sensi = sensi + 0.25;
  }

  if (Controller.ButtonDown.pressing()) {
    sensi = sensi -0.25;
  }


  }


}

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

  //FIRST WAY

  int x = 0;
  // while (true){
  //   while (x < 159) {
  //     Brain.Screen.drawCircle(x, 45, 10);
  //     wait(0.1, seconds);
  //     Brain.Screen.clearScreen();
  //     x= x+1;
      
  //   }

  //   while (x > 0){
  //     Brain.Screen.drawCircle(x, 45, 10);
  //     wait(0.1, seconds);
  //     Brain.Screen.clearScreen();
  //     x= x-1;
      
  //   }
  // }




  //Second way of doing this
  int y = 0;
  bool isMovingUp = 0;
  bool isMovingRight = 1;
  while (true) {
    
    Brain.Screen.drawCircle(x, y, 10);
    wait(0.1, seconds);
    Brain.Screen.clearScreen();

    if (isMovingRight==1){
      x = x + 5;
    } else {
      x = x - 5;
    }
    if (isMovingUp==0){
      y = y + 5;

    }else {
      y = y - 5;
    }
    if (x >149){
      isMovingRight = 0;
    } else if (x < 10){
      isMovingRight = 1;
    }

    if (y >97){
      isMovingUp = 1;
    } else if (y < 10){
      isMovingUp = 0;
    }

  }
}

//this was made quite quickly, with some leftover parts, over a few hours, it works? can be a starting point for other projects.
//quite rough, but at least it works.

#include <Wire.h>
// #include <LiquidCrystal_I2C.h>
#include <DIYables_LCD_I2C.h>
#include <arduino-timer.h>

#define ENCODER_A_PIN 2
#define ENCODER_B_PIN 3
#define SWITCH_PIN    1

int redLED = 4;
int greenLED = 5;
int buzzer = 6;


bool timerON = false;
auto timer =timer_create_default();
double encoderPosCount = 0;
int lastEncoded = 0;
bool knob = false;
bool rotaryDisabled = 0;
const int relayPin = 6;

uint8_t row1 = 0;
uint8_t row2 = 1;

int timerState = 0;

double Test = 100;

// LiquidCrystal_I2C lcd(0x27,16,2);
DIYables_LCD_I2C lcd(0x27, 16, 2);


void(* resetFunc) (void) = 0;
void setup() {
  // put your setup code here, to run once:
  lcd.init(); // initialize the lcd
  lcd.backlight();
  Serial.begin(9600);
  pinMode(redLED, OUTPUT);
  pinMode(greenLED, OUTPUT);
  pinMode(buzzer, OUTPUT);
  lcd.printCenter("TIMER", row1);
  pinMode(relayPin, OUTPUT);
  pinMode(ENCODER_A_PIN, INPUT);
  pinMode(ENCODER_B_PIN, INPUT);
  pinMode(SWITCH_PIN, INPUT);



  timer.every(1000, everySecond);
  attachInterrupt(digitalPinToInterrupt(ENCODER_A_PIN), read_quadrature, CHANGE);
  attachInterrupt(digitalPinToInterrupt(ENCODER_B_PIN), read_quadrature, CHANGE);

}

void loop() {
  // put your main code here, to run repeatedly:
  lcd.clearRow(1);
timer.tick();
    // lcd.setCursor(1, 1);
    // lcd.write(encoderPosCount);
    if (digitalRead(SWITCH_PIN) == LOW){
      resetFunc();
     delay(10);
     if (digitalRead(SWITCH_PIN) == LOW){
       Serial.println("Switch Pressed");
     }
   }

  //  Serial.print("Position: ");
  //  Serial.println(encoderPosCount, DEC);
  // //  lcd.setCursor(5, 1);

  // rotaryDisabled = 1;
    lcd.setCursor(6, 1);
    lcd.print(encoderPosCount, row2);
    
    // lcd.print(Test, row2);


    if (encoderPosCount ==0 && timerON){
      timerExpired();
      timer.cancel();
      encoderPosCount = 0;
    }

    // timer.at(0, timerExpired);

//     if (digitalRead(SWITCH_PIN) == LOW && timerState == 0){
//       timerState = 1;

// if (encoderPosCount > 0) {
  
// }

// }
delay(100);
}

void read_quadrature(){  

  // if (rotaryDisabled==1){ 
  //   return;
  // }
  timerON = true;
  int MSB = digitalRead(ENCODER_A_PIN); // MSB = most significant bit
  int LSB = digitalRead(ENCODER_B_PIN); // LSB = least significant bit

  int encoded = (MSB << 1) | LSB; // Converting the 2 pin value to single number
  int sum  = (lastEncoded << 2) | encoded; // Adding it to the previous encoded value

  if(sum == 0b1101 || sum == 0b0100 || sum == 0b0010 || sum == 0b1011) encoderPosCount++;
  if(sum == 0b1110 || sum == 0b0111 || sum == 0b0001 || sum == 0b1000) encoderPosCount--;

  lastEncoded = encoded; // Store this value for next time
  delay(100);
}

bool timerExpired(){
  //Buzzer Sounds
  digitalWrite(buzzer, HIGH);
  delay(500);
  digitalWrite(buzzer, LOW);
  delay(500);
  return true;
}


bool everySecond(){
  if (encoderPosCount >0.0){
    encoderPosCount--;
  }
  // Test=Test-1;
  return true;
}



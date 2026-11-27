#include <DHT11.h>
DHT11 dht11(13);



void setup() {
  // put your setup code here, to run once:
  Serial.begin(9600);
}

void loop() {
  // put your main code here, to run repeatedly:
  int temp = 0;
  int humidity = 0;
  int result = dht11.readTemperatureHumidity(temp, humidity);

  Serial.print("Temperature: ");
  Serial.print(temp);
  Serial.print(" C \ Humidity: ");
  Serial.print(humidity);
  Serial.println("%");
  delay(500);
}

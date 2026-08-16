// ====== Pin Definitions ======
#define ENA 5    // Enable pin for Left motors (PWM)
#define IN1 2    // Left motor direction pin 1
#define IN2 3    // Left motor direction pin 2

#define ENB 6    // Enable pin for Right motors (PWM)
#define IN3 4    // Right motor direction pin 1
#define IN4 7    // Right motor direction pin 2

// Motor speed (0–255)
int motorSpeed = 180;

void setup() {
  // Setup motor pins
  pinMode(ENA, OUTPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);

  pinMode(ENB, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);

  Serial.begin(9600);
  Serial.println("Robot Ready. Waiting for commands...");
}

// ====== Motor Functions ======
void moveForward() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);

  analogWrite(ENA, motorSpeed);
  analogWrite(ENB, motorSpeed);
}

void moveBackward() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);

  analogWrite(ENA, motorSpeed);
  analogWrite(ENB, motorSpeed);
}

void turnLeft() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, HIGH);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);

  analogWrite(ENA, motorSpeed);
  analogWrite(ENB, motorSpeed);
}

void turnRight() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, HIGH);

  analogWrite(ENA, motorSpeed);
  analogWrite(ENB, motorSpeed);
}

void stopMotors() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);

  analogWrite(ENA, 0);
  analogWrite(ENB, 0);
}

// ====== Main Loop ======
void loop() {
  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    command.trim();  // Remove spaces/newlines

    if (command == "FORWARD") {
      moveForward();
      Serial.println("Moving Forward");
    } 
    else if (command == "BACKWARD") {
      moveBackward();
      Serial.println("Moving Backward");
    } 
    else if (command == "LEFT") {
      turnLeft();
      Serial.println("Turning Left");
    } 
    else if (command == "RIGHT") {
      turnRight();
      Serial.println("Turning Right");
    } 
    else if (command == "STOP") {
      stopMotors();
      Serial.println("Stopped");
    }
  }
}

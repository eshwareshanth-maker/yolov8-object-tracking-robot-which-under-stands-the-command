# yolov8-object-tracking-robot-which-under-stands-the-command

# Voice-Controlled Intelligent Object Tracking & Navigation Robot (YOLOv8 & Speech Recognition)

## Overview
This repository contains a comprehensive, intelligent mobile robotic system that combines **advanced speech recognition**, **natural language processing (NLP) keyword extraction**, and **YOLOv8-based computer vision** with an **Arduino microcontroller backend**[cite: 12, 13]. The robot listens to free-form voice commands, intelligently normalizes and isolates target descriptions (e.g., standardizing any variant phrase into a clean `"find <color> <object>"` command), tracks the target in real time via YOLOv8, and autonomously navigates toward it using differential drive steering[cite: 12, 13].

**Author:** Eshanth Eshwar M[cite: 12, 13]  
**Email:** eshwareshanth@gmail.com[cite: 12, 13]

---

## Key Intelligent Features
* **Speech-to-Text Pipeline:** Captures ambient voice instructions via microphone, filters out noise using Google Speech Recognition, and converts spoken phrases into standard text input strings[cite: 12].
* **Intent Normalization & Keyword Extraction:** Dynamically parses free-form voice input to locate key trigger words (such as "find"), instantly stripping away conversational filler and extracting standard parameters for the target color and object name (e.g., converting variations into a clean command sequence like `"find red chair"`)[cite: 12].
* **YOLOv8 Object Detection & Tracking:** Utilizes cutting-edge computer vision models to accurately detect, bind, and track the targeted object across a live video stream[cite: 12].
* **Dynamic Color Classification:** Computes dominant HSV color profiles over bounding box regions of interest (ROI) to classify object color attributes accurately in real time[cite: 12].
* **Interactive Confirmation & Autonomous Navigation:** Prompts the user for verification via text-to-speech feedback (`pyttsx3`) before executing proportional tracking actions (`FORWARD`, `LEFT`, `RIGHT`, `STOP`) communicated over Serial to the robot base[cite: 12, 13].

---

## Repository Structure & Components

### 1. Vision & Intelligence Hub (`track (final).py`)
* Handles microphone listening routines, speech recognition API calls, NLP string parsing for target extraction, YOLOv8 frame inference, and directional calculation logic[cite: 12].
* Employs state management (`idle`, `searching`, `waiting_confirmation`, `moving`) to handle the navigation workflow safely[cite: 12].

### 2. Motor Driver Firmware (`sketch_aug16a.ino`)
* Runs on an Arduino microcontroller to execute differential drive commands received over Serial communication (`9600` baud)[cite: 13].
* Manages PWM speed scaling and motor direction pins to control movement behavior[cite: 13].

---

## Hardware Pin Configuration

### Arduino Motor Driver Connections
| Component / Pin | Arduino Pin | Description |
| :--- | :--- | :--- |
| **ENA** | `Pin 5` | Left motors PWM speed control (`analogWrite`)[cite: 13] |
| **IN1** | `Pin 2` | Left motor direction pin 1 (`digitalWrite`)[cite: 13] |
| **IN2** | `Pin 3` | Left motor direction pin 2 (`digitalWrite`)[cite: 13] |
| **ENB** | `Pin 6` | Right motors PWM speed control (`analogWrite`)[cite: 13] |
| **IN3** | `Pin 4` | Right motor direction pin 1 (`digitalWrite`)[cite: 13] |
| **IN4** | `Pin 7` | Right motor direction pin 2 (`digitalWrite`)[cite: 13] |

---

## Software & Library Prerequisites

### Python Dependencies (`pip install`)
* `opencv-python` (`cv2`)[cite: 12]
* `ultralytics` (for YOLOv8)[cite: 12]
* `SpeechRecognition`[cite: 12]
* `pyttsx3`[cite: 12]
* `numpy`[cite: 12]
* `requests`[cite: 12]

### Arduino IDE Requirements
* Standard Arduino Core libraries (`Arduino.h`)[cite: 13]

---

## Usage Instructions
1. **Hardware Wiring:** Assemble your chassis, connect the dual motors to your motor driver, and wire the control lines to Arduino Pins 2 through 7 as defined in the pin table[cite: 13].
2. **Flash Firmware:** Open and upload `sketch_aug16a.ino` onto your Arduino microcontroller board via the Arduino IDE[cite: 13].
3. **Launch Vision Script:** Connect your webcam and microphone, then run the Python script (`track (final).py`)[cite: 12].
4. **Voice Interaction:**
   * Press **`C`** on your keyboard to activate speech input listening mode[cite: 12].
   * Speak naturally (e.g., *"Can you please find the red chair"*); the system will intelligently capture, normalize, and extract the standard command parameters (`"find red chair"`) and initiate YOLOv8 tracking[cite: 12].
   * Verify prompts via voice when requested, and press **`Q`** at any time to terminate the program[cite: 12].

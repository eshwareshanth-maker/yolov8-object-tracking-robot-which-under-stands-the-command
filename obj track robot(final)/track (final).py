#=======================================================================================================================================================================
#Author: Eshanth Eshwar M
#email: eshwareshanth@gmail.com
#==========================================================================================================================================================================


import os
import cv2
import requests
import speech_recognition as sr
import pyttsx3
import mediapipe as mp
import numpy as np


MODEL_URL = "https://storage.googleapis.com/mediapipe-models/object_detector/efficientdet_lite0/float16/1/efficientdet_lite0.tflite"
MODEL_PATH = "efficientdet_lite0.tflite"

def download_model():
    if not os.path.exists(MODEL_PATH):
        print("[INFO] Downloading Mediapipe model...")
        r = requests.get(MODEL_URL, stream=True)
        with open(MODEL_PATH, "wb") as f:
            for chunk in r.iter_content(chunk_size=8192):
                f.write(chunk)
        print("[INFO] Model saved.")
    else:
        print("[INFO] Model already exists.")

download_model()


try:
    from mediapipe.tasks import python
    from mediapipe.tasks.python import vision
except ImportError:
    raise ImportError("Please update Mediapipe: pip install --upgrade mediapipe")

base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.ObjectDetectorOptions(base_options=base_options, score_threshold=0.5)
detector = vision.ObjectDetector.create_from_options(options)


engine = pyttsx3.init()
recognizer = sr.Recognizer()
mic = sr.Microphone()

def speak(text):
    print("[ROBOT]:", text)
    engine.say(text)
    engine.runAndWait()

def listen_command(timeout=5, phrase_limit=5):
    with mic as source:
        recognizer.adjust_for_ambient_noise(source)
        print("[INFO] Listening...")
        try:
            audio = recognizer.listen(source, timeout=timeout, phrase_time_limit=phrase_limit)
            cmd = recognizer.recognize_google(audio).lower()
            print("[USER]:", cmd)
            return cmd
        except:
            return ""


def get_dominant_color(frame, bbox):
    x, y, w, h = bbox
    roi = frame[y:y+h, x:x+w]
    if roi.size == 0:
        return "unknown", (0, 255, 0)

    roi_hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
    avg_color = np.mean(roi_hsv.reshape(-1, 3), axis=0)

    h, s, v = avg_color
    if s < 60 and v > 200:
        return "white", (255, 255, 255)
    if v < 50:
        return "black", (0, 0, 0)
    if h < 10 or h > 170:
        return "red", (0, 0, 255)
    if 10 < h < 30:
        return "orange", (0, 165, 255)
    if 30 < h < 45:
        return "yellow", (0, 255, 255)
    if 45 < h < 85:
        return "green", (0, 255, 0)
    if 85 < h < 130:
        return "blue", (255, 0, 0)
    if 130 < h < 160:
        return "purple", (255, 0, 255)

    return "unknown", (200, 200, 200)


def navigate_object(frame, bbox):
    h, w, _ = frame.shape
    x, y, bw, bh = bbox
    cx, cy = x + bw // 2, y + bh // 2
    center_x, center_y = w // 2, h // 2

    dx = cx - center_x
    area = bw * bh

    if area > 80000:   # Close enough
        return "STOP"

    if abs(dx) > 60:
        return "LEFT" if dx < 0 else "RIGHT"

    return "FORWARD"


cap = cv2.VideoCapture(0)

target_object = None
target_color = None
found_object = None
state = "idle"   # idle | searching | waiting_confirmation | moving

speak("System ready. Press C to give a command.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    detection_result = detector.detect(mp_image)

    found_object = None
    for det in detection_result.detections:
        bbox = det.bounding_box
        x, y, w_box, h_box = bbox.origin_x, bbox.origin_y, bbox.width, bbox.height
        obj_name = det.categories[0].category_name.lower()

        detected_color, color_bgr = get_dominant_color(frame, (x, y, w_box, h_box))

        cv2.rectangle(frame, (x, y), (x + w_box, y + h_box), color_bgr, 2)
        cv2.putText(frame, f"{detected_color} {obj_name}", (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, color_bgr, 2)

        if state == "searching" and target_object in obj_name:
            if detected_color == target_color:
                found_object = (obj_name, (x, y, w_box, h_box))

  
    if state == "searching" and found_object:
        speak(f"{target_color} {found_object[0]} found. Do you want me to go near it?")
        state = "waiting_confirmation"


    if state == "waiting_confirmation":
        confirmed = False
        while not confirmed:
            response = listen_command(timeout=4, phrase_limit=3)

            if "no" in response:
                speak("Okay, I will go near it.")
                state = "moving"
                confirmed = True
            elif "yes" in response:
                speak("Okay, I will not go.")
                state = "idle"
                confirmed = True
            else:
                speak("I didn't understand. Please say yes or no.")

   
    if state == "moving" and found_object:
        action = navigate_object(frame, found_object[1])
        print(f"[ACTION]: {action}")
        if action == "STOP":
            speak("I have reached the object.")
            state = "idle"
        else:
           
            pass

    cv2.imshow("Robot Camera", frame)
    key = cv2.waitKey(1) & 0xFF

  
    if key == ord('q'):
        break

    if key == ord('c'):
        command = listen_command()

        if "find" in command:
            parts = command.replace("find", "").strip().split(" ", 1)
            if len(parts) == 2:
                target_color, target_object = parts[0], parts[1]
                speak(f"Searching for {target_color} {target_object}")
                state = "searching"
            else:
                speak("Please say both a color and an object, for example: find red chair.")

        elif "stop" in command:
            state = "idle"
            target_object = None
            target_color = None
            found_object = None
            speak("Stopped.")

cap.release()
cv2.destroyAllWindows()

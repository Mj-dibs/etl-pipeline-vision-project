import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import time
import os
import pandas as pd

# Set up detector.
base_options = python.BaseOptions(model_asset_path='detector.tflite')
options = vision.FaceDetectorOptions(base_options=base_options)
detector = vision.FaceDetector.create_from_options(options)

def log_event(confidence):
    """Appends a detection event to the raw CSV."""
    file_path = r'\\wsl.localhost\Ubuntu-20.04\home\mj\aws-etl-pipeline\data\raw\monitoring_log.csv'
    event = {
        "event_id": f"EVT-{int(time.time())}",
        "timestamp": time.strftime('%Y-%m-%d %H:%M:%S'),
        "confidence_score": round(float(confidence), 2),
        "sensor_id": "HP_ELITEBOOK_CAM_01"
    }
    df = pd.DataFrame([event])
    df.to_csv(file_path, mode='a', index=False, header=not os.path.exists(file_path))
    print(f" [+] [LOGGED] Face detected with {confidence*100:.1f}% confidence.")

# Open the Camera (0 is usually the default)
cap = cv2.VideoCapture(0)

print("--- VISION MONITOR ACTIVE (Press Ctrl+C to stop) ---")

try:
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            continue

        # 1. Convert BGR to RGB
        # Since Tasks API requires an 'mp.Image' object instead of just a raw RGB array
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=frame_rgb)

        # 2. Run detection
        detection_result = detector.detect(mp_image)

        # 3. Access the results
        if detection_result.detections:
            for detection in detection_result.detections:
                score = detection.categories[0].score
                log_event(score)
                
                # Time delay
                time.sleep(2)

except KeyboardInterrupt:
    print("\n[!] Shutting down Vision Monitor.")
finally:
    # Important: Close the detector and camera properly
    detector.close()
    cap.release()

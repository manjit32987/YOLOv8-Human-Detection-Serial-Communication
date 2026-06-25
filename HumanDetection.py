from ultralytics import YOLO
import cv2
import serial
import time

# Connect to ESP32
ser = serial.Serial("COM10", 115200)  # Change COM7 to your ESP32 port
time.sleep(2)

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open webcam
cap = cv2.VideoCapture(0)

while True:

    # Read frame from webcam
    ret, frame = cap.read()

    if not ret:
        break

    # Detect objects
    results = model(frame)

    # Assume no human is detected
    person_detected = False

    # Check all detected objects
    for result in results:
        for box in result.boxes:

            class_id = int(box.cls[0])

            # COCO class 0 = Person
            if class_id == 0:

                person_detected = True

                # Get box coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0])

                # Draw box around person
                cv2.rectangle(
                    frame,
                    (x1, y1),
                    (x2, y2),
                    (0, 255, 0),
                    2
                )

                # Write "Person" above box
                cv2.putText(
                    frame,
                    "Person",
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0),
                    2
                )

    # If a human is detected
    if person_detected:

        # Show text on screen
        cv2.putText(
            frame,
            "HUMAN DETECTED",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            3
        )

    

    else:

        # Show text if no human found
        cv2.putText(
            frame,
            "NO HUMAN DETECTED",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )

    # Display camera window
    cv2.imshow("Human Detection", frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
ser.close()
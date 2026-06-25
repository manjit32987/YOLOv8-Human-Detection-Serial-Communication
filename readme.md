# Real-Time Human Detection System using YOLOv8 and OpenCV

## Project Description

This project demonstrates real-time human detection using the YOLOv8 deep learning model and OpenCV. The system captures live video from a webcam, detects human presence, displays detection results on the screen, and sends a serial signal to an external controller for further actions.


# Software Requirements

Before starting the project, install the following software.

## 1. Arduino IDE

Arduino IDE is used to upload the firmware to the controller.

Download Link:

https://www.arduino.cc/en/software

---

## 2. Visual Studio Code (VS Code)

VS Code is used for writing and running the Python program.

Download Link:

https://code.visualstudio.com/

---

# Python Library Installation

Open Command Prompt and install the required Python libraries.

## Step 1: Install OpenCV

```bash
pip install opencv-python
```

OpenCV is used to access the webcam and process video frames.

---

## Step 2: Install YOLOv8 (Ultralytics)

```bash
pip install ultralytics
```

Ultralytics provides the YOLOv8 model used for human detection.

---

## Step 3: Install PySerial

```bash
pip install pyserial
```

PySerial is used for serial communication between Python and the controller.

---

# Finding the COM Port

Before running the project, identify the COM port of your controller.

## Procedure

1. Connect the controller to your computer.
2. Press **Windows + X**.
3. Select **Device Manager**.
4. Expand **Ports (COM & LPT)**.
5. Note the COM port number.

### Device Manager

![Device Manager](./images/Devicemanager.png)

*Here you can view all connected devices and their assigned COM ports.*

---

# Selecting Board and Port in Arduino IDE

After identifying the COM port:

1. Open Arduino IDE.
2. Navigate to:

```text
Tools → Board
```

3. Select the appropriate board.
4. Navigate to:

```text
Tools → Port
```

5. Select the COM port observed in Device Manager.

### Board and Port Selection

![Board and Port Selection](./images/PortandDeviceSelect.png)

---

# Uploading the Arduino Program

Open the Arduino sketch and upload it to the controller.

## Compile the Code

Click the **Verify** button to compile the code.

## Upload the Code

Click the **Upload** button.

Wait until the following message appears:

```text
Done Uploading
```

### Arduino IDE

![Arduino IDE](./images/arduinoIDE.png)

---

# Hardware Setup

The onboard LED connected to **GPIO2** is used as a visual indicator.

### Working

When a human is detected:

* Python sends the value `'1'`
* The controller receives the value
* The onboard LED blinks

### ESP32 Onboard LED (GPIO2)

![ESP32 GPIO2](./images/INBUILTLED\(GPIO2\).png)

---

# Running the Python Program

Open the project in VS Code.

## Configure the COM Port

Verify the COM port in the Python script:

```python
ser = serial.Serial("COM7", 115200)
```

Replace `COM7` with the COM port assigned to your controller.

---

## Run the Program

Open the terminal and execute:

```bash
python HumanDetection.py
```

---

# Output

The webcam window will open and begin performing real-time human detection.

## Human Detected

* A bounding box is drawn around the detected person.
* "HUMAN DETECTED" is displayed on the screen.
* A serial signal is transmitted.
* The onboard LED blinks.

## No Human Detected

* "NO HUMAN DETECTED" is displayed on the screen.

### VS Code Output

![VS Code](./images/VScode.png)

---

# Project Workflow

```text
Webcam
   │
   ▼
OpenCV Frame Capture
   │
   ▼
YOLOv8 Detection
   │
   ▼
Human Detected?
   │
 ┌─┴─┐
 │Yes│
 └─┬─┘
   │
   ▼
Send Serial Signal
   │
   ▼
LED Blink

No
 │
 ▼
Display "NO HUMAN DETECTED"
```

---

# Technologies Used

* Python
* OpenCV
* YOLOv8
* PySerial
* Arduino IDE
* Visual Studio Code
* Computer Vision
* Deep Learning

---

# Conclusion

This project successfully demonstrates real-time human detection using YOLOv8 and OpenCV. By integrating computer vision with serial communication, the system can detect human presence and trigger external actions. The project serves as a practical example of combining Artificial Intelligence with Embedded Systems and can be extended for surveillance, automation, smart monitoring, and security applications.

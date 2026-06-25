\# Real-Time Human Detection System using YOLOv8 and OpenCV



\## Project Description



This project demonstrates real-time human detection using the YOLOv8 deep learning model and OpenCV. The system captures live video from a webcam, detects human presence, displays the detection result on the screen, and sends a serial signal to an external controller for further action.







\# Software Requirements



Before starting, install the following software.



\## 1. Arduino IDE

https://www.arduino.cc/en/software

\## 2. Visual Studio Code (VS Code)

https://code.visualstudio.com/









\# Open Command Prompt and install the required libraries.



\## Step 1: Install OpenCV



```bash

pip install opencv-python

```



OpenCV is used to access the webcam and display video frames.



\---



\## Step 2: Install YOLOv8 (Ultralytics)



```bash

pip install ultralytics

```



\## Step 3: Install PySerial



```bash

pip install pyserial

```



\# Finding the COM Port



Before running the project, identify the COM port of your board.



\## Procedure



1\. Connect the board to your computer.

2\. Press \*\*Windows + X\*\*.

3\. Select \*\*Device Manager\*\*.

4\. Expand \*\*Ports (COM \& LPT)\*\*.

5\. Note the COM port number.





\###  Find your Device COM port 

!\[Device Manager](./images/Devicemanager.png)  

\*Here you can see all your connected device and connected PORT.\*



\---



\# Selecting Board and Port in Arduino IDE



After identifying the COM port:



1\. Open Arduino IDE.

2\. Navigate to:



```text

Tools → Board

```



3\. Select the correct board.

4\. Navigate to:



```text

Tools → Port

```



5\. Select the COM port observed in Device Manager.



\## ArduinoIDE Tools



!\[Device Manager](./images/PortandDeviceSelect.png) 



\---



\# Arduino Program Upload



Open the Arduino sketch.



\### Compile



Click the Verify button.



\### Upload



Click the Upload button.



Wait until:



```text

Done Uploading

```



appears.



\## Arduino IDE

!\[Device Manager](./images/arduinoIDE.png) 



\---



\# Hardware Setup



The onboard LED connected to GPIO2 is used as an indicator.



When a human is detected:



\* Python sends the value '1'

\* The controller receives the value

\* The onboard LED blinks



\## ESP32 

!\[Device Manager](./images/INBUILTLED(GPIO2).png) 





\---



\# Running the Python Program



Open VS Code.



1\. Open the project folder.

2\. Open HumanDetection.py.

3\. Verify the COM port:



```python

ser = serial.Serial("COM7", 115200)

```



Replace COM7 with your actual port.



4\. Run the script.



Command:



```bash

python HumanDetection.py

```



\---



\# Output



The webcam window opens.



\### When a Human is Detected



\* Bounding box is drawn.

\* HUMAN DETECTED message appears.

\* Serial signal is transmitted.

\* LED blinks.



\### When No Human is Detected



\* NO HUMAN DETECTED message appears.



\## VS CODE 

!\[Device Manager](./images/VScode.png) 



\---



\# Project Workflow



```text

Webcam

&#x20;  │

&#x20;  ▼

OpenCV Frame Capture

&#x20;  │

&#x20;  ▼

YOLOv8 Detection

&#x20;  │

&#x20;  ▼

Human Detected?

&#x20;  │

&#x20;┌─┴─┐

&#x20;│Yes│

&#x20;└─┬─┘

&#x20;  │

Send Serial Signal

&#x20;  │

&#x20;  ▼

LED Blink



No

&#x20;│

&#x20;▼

Display "NO HUMAN DETECTED"

```



\---



\# Technologies Used



\* Python

\* OpenCV

\* YOLOv8

\* PySerial

\* Arduino IDE

\* Visual Studio Code

\* Computer Vision



\---



\# Conclusion



This project successfully demonstrates real-time human detection using YOLOv8 and OpenCV. By integrating computer vision with serial communication, the system can detect human presence and trigger external actions, making it suitable for surveillance, automation, smart monitoring, and AI-based embedded applications.




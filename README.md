# Real-Time Object Detection System using YOLOv8

## Project Overview
This project implements a **Real-Time Object Detection System** using deep learning. The system detects multiple objects in images and videos using a pretrained YOLOv8 model and displays the results through an interactive Streamlit web application.

Users can upload images or videos and the system automatically detects objects and highlights them with bounding boxes.

---

## Demo Video


https://github.com/user-attachments/assets/2b2b7ff2-120c-4e49-b776-fbf350509f9d


---

## Features

- Real-time object detection
- Detect objects in **images**
- Detect objects in **videos**
- Supports image formats **JPG, JPEG, PNG, HEIC**
- Supports video formats **MP4, MOV, AVI**
- Displays **bounding boxes and labels**
- Simple **Streamlit web interface**

---

## Technologies Used

- Python
- YOLOv8 (Ultralytics)
- OpenCV
- Streamlit
- NumPy
- Pillow
- pillow-heif

---

## Dataset

The object detection model used in this project is pretrained on the **COCO (Common Objects in Context) Dataset**.

Dataset details:
- 330,000+ images
- 80 object categories

Examples of detectable objects include:

- Person
- Car
- Dog
- Laptop
- Cell Phone
- Bottle
- Chair
- Bicycle
- Bus

---

## Project Structure

```text
Real-Time-Object-Detection-YOLOv8/
│
├── app.py
├── smart_surveillance.py
├── requirements.txt
├── demo_video.mp4
└── README.md
```
---

## Installation

1. Clone the repository

git clone https://github.com/AryanDekate12/Real-Time-Object-Detection-YOLOv8.git

2. Navigate to the project directory

cd Real-Time-Object-Detection-YOLOv8

3. Install dependencies

pip install -r requirements.txt

---

## Run the Application

Start the Streamlit app using:

streamlit run app.py

After running the command, the application will automatically open in your browser.

---

### Run Real-Time Webcam Detection

```
python smart_surveillance.py
```

This starts **real-time object detection using your webcam**.

---

## How to Use

1. Run either the Streamlit app or the webcam script.
2. Upload an **image or video** (in the web app) or use the **webcam script**.
3. The model processes the input.
4. Detected objects are highlighted with **bounding boxes and labels**.

---

## Applications

Object detection technology can be used in:

- Surveillance systems
- Autonomous vehicles
- Robotics
- Smart traffic monitoring
- Security systems
- Retail analytics

---

## Conclusion

This project demonstrates how deep learning models such as YOLOv8 can be used to perform real-time object detection in images and videos. The system provides a simple and interactive interface to visualize object detection results using modern computer vision techniques.

---

## Author
Aryan Dekate

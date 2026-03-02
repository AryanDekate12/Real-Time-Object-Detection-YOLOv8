import streamlit as st
import cv2
import numpy as np
from ultralytics import YOLO
from PIL import Image
import pillow_heif
import tempfile

pillow_heif.register_heif_opener()

st.title("Real-Time Object Detection using YOLOv8")

model = YOLO("yolov8s.pt")

option = st.selectbox(
    "Choose input type",
    ["Image", "Video"]
)

# ---------------- IMAGE DETECTION ---------------- #

if option == "Image":

    uploaded_file = st.file_uploader(
        "Upload Image",
        type=["jpg", "jpeg", "png", "heic"]
    )

    if uploaded_file is not None:

        image = Image.open(uploaded_file)
        image_np = np.array(image)

        results = model(image_np, conf=0.5)

        annotated_frame = results[0].plot()

        st.image(
            annotated_frame,
            caption="Detected Objects",
            use_container_width=True
        )

# ---------------- VIDEO DETECTION ---------------- #

if option == "Video":

    uploaded_video = st.file_uploader(
        "Upload Video",
        type=["mp4", "mov", "avi"]
    )

    if uploaded_video is not None:

        tfile = tempfile.NamedTemporaryFile(delete=False)
        tfile.write(uploaded_video.read())

        cap = cv2.VideoCapture(tfile.name)

        stframe = st.empty()

        while cap.isOpened():

            ret, frame = cap.read()
            if not ret:
                break

            results = model(frame, conf=0.5)

            annotated_frame = results[0].plot()

            annotated_frame = cv2.cvtColor(
                annotated_frame,
                cv2.COLOR_BGR2RGB
            )

            stframe.image(
                annotated_frame,
                use_container_width=True
            )

        cap.release()
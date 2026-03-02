import cv2
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolov8s.pt")

# Open webcam (0) or video file
cap = cv2.VideoCapture(0)

person_count = 0
car_count = 0

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame, conf=0.6)

    person_count = 0
    car_count = 0

    for r in results:
        boxes = r.boxes
        for box in boxes:

            cls = int(box.cls[0])
            label = model.names[cls]

            if label == "person":
                person_count += 1

            if label == "car":
                car_count += 1

    annotated_frame = results[0].plot()

    cv2.putText(annotated_frame, f"Persons: {person_count}", (20,40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.putText(annotated_frame, f"Cars: {car_count}", (20,80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

    cv2.imshow("AI Smart Surveillance", annotated_frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
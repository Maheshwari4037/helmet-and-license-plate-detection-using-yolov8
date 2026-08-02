from ultralytics import YOLO
import cv2
from tkinter import filedialog, Tk
import os
from datetime import datetime

# Load model
model = YOLO("model/best.pt")

# Class names (MUST match data.yaml order)
CLASS_NAMES = ["Helmet", "Non-helmet", "Rider", "Licence_plate"]

# Select image
Tk().withdraw()
img_path = filedialog.askopenfilename()

if img_path:
    image = cv2.imread(img_path)
    results = model(image, conf=0.5)

    boxes = results[0].boxes
    detected_classes = [int(c) for c in boxes.cls.tolist()]

    # Check violation
    violation = ("Rider" in [CLASS_NAMES[i] for i in detected_classes]) and \
                ("Non-helmet" in [CLASS_NAMES[i] for i in detected_classes])

    annotated = results[0].plot()

    if violation:
        # Create output folder if not exists
        os.makedirs("outputs/violations/images", exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_path = f"outputs/violations/images/violation_{timestamp}.jpg"

        cv2.imwrite(save_path, annotated)
        cv2.putText(annotated, "VIOLATION DETECTED",
                    (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
                    1.2, (0, 0, 255), 3)

    cv2.imshow("Image Detection", annotated)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
